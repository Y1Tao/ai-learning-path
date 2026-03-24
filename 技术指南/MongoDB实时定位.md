# MongoDB 实现实时位置查询（LBS）技术方案

在智慧物流、网约车或外卖配送场景中，**“查找附近的车辆/司机”** 是一个极高频且核心的查询需求。MongoDB 提供了非常强大的地理空间索引（Geospatial Indexes）来原生支持此类查询。

## 1. 核心原理：`2dsphere` 索引

MongoDB 使用 **`2dsphere`** 索引来支持球面几何计算（即考虑地球曲率），这对于 GPS 坐标（经纬度）是必须的。

*   **数据格式**：必须遵循 **GeoJSON** 标准。
*   **点（Point）格式**：
    ```json
    {
      "type": "Point",
      "coordinates": [ <经度 longitude>, <纬度 latitude> ] // 注意：先经度，后纬度！
    }
    ```

## 2. 数据结构设计

对于“实时位置”场景，我们通常维护一个**“车辆实时状态表”**（`vehicle_realtime`）。该表只存储每辆车的**最新位置**（即 1 辆车 = 1 个文档），历史轨迹存入 InfluxDB 或 MongoDB 的历史表。

### 集合：`vehicle_realtime`

```javascript
{
  "_id": "V10001",              // 车辆唯一ID
  "driver_name": "张三",
  "status": "IDLE",             // 状态：空闲、运送中、离线
  "location": {                 // GeoJSON 对象
    "type": "Point",
    "coordinates": [ 120.153, 30.287 ] // [经度, 纬度]
  },
  "last_update_time": ISODate("2023-10-27T10:00:05Z") // 最后上报时间
}
```

### 创建索引

必须在 `location` 字段上创建 `2dsphere` 索引。为了支持按状态过滤（如“只找空闲的车”），通常创建**复合索引**。

```javascript
// 复合索引：先筛选状态，再查位置
db.vehicle_realtime.createIndex({ "status": 1, "location": "2dsphere" });
```

## 3. 核心查询场景

### 场景 A：查找附近的车辆（`$near`）
**需求**：查找距离我（[120.15, 30.28]）最近的空闲车辆，按距离排序，限制 10 辆，最大距离 5 公里。

```javascript
db.vehicle_realtime.find({
  "status": "IDLE", // 复合索引前缀
  "location": {
    "$near": {
      "$geometry": {
        "type": "Point",
        "coordinates": [ 120.15, 30.28 ] // 我的位置
      },
      "$maxDistance": 5000, // 最大距离（米）
      "$minDistance": 0     // 最小距离（可选）
    }
  }
}).limit(10)
```
*   **特点**：自动按距离由近到远排序。

### 场景 B：查找圆形区域内的车辆（`$geoWithin` + `$centerSphere`）
**需求**：查找半径 3 公里内的所有车辆（不排序，性能优于 `$near`）。

```javascript
db.vehicle_realtime.find({
  "location": {
    "$geoWithin": {
      "$centerSphere": [
        [ 120.15, 30.28 ], // 中心点
        3 / 6378.1         // 半径弧度 = 距离(km) / 地球半径(km)
      ]
    }
  }
})
```

### 场景 C：查找多边形围栏内的车辆（`$geoWithin` + `$polygon`）
**需求**：判断车辆是否在某个行政区或电子围栏内。

```javascript
db.vehicle_realtime.find({
  "location": {
    "$geoWithin": {
      "$geometry": {
        "type": "Polygon",
        "coordinates": [[
          [ 120.1, 30.1 ], [ 120.2, 30.1 ], [ 120.2, 30.2 ], [ 120.1, 30.2 ], [ 120.1, 30.1 ] // 首尾闭合
        ]]
      }
    }
  }
})
```

## 4. 高并发更新与性能优化

在实时场景下，几万辆车每隔几秒就要 Update 一次位置，这会带来巨大的**写压力**。

### 优化策略 1：部分更新（Partial Update）
使用 `$set` 只更新位置和时间字段，避免全文档替换。
```javascript
db.vehicle_realtime.updateOne(
  { "_id": "V10001" },
  { 
    "$set": { 
      "location.coordinates": [ 120.154, 30.288 ],
      "last_update_time": new Date()
    } 
  }
);
```

### 优化策略 2：懒更新（Throttling）
并不是每次 GPS 上报（如 3秒/次）都需要写入数据库。可以由服务端进行**过滤**：
*   如果位移距离 < 10米，不更新 DB。
*   或者强制限制每辆车每 15-30 秒才落盘一次 DB（中间状态存 Redis）。
*   **理由**：“查找附近的车”通常不需要厘米级的实时性，秒级延迟完全可接受。

### 优化策略 3：分片（Sharding）
如果车辆数达到百万级，必须分片。
*   **分片键**：建议使用 `hashed(_id)` 或 `hashed(vehicle_id)` 保证写请求均匀分布。
*   **注意**：`$near` 查询在分片集群中可能受限（早期版本要求带分片键，新版本已优化但性能不如非分片），建议优先使用 `$geoWithin`。

## 5. 总结：MongoDB vs Redis GEO

| 特性 | MongoDB (`2dsphere`) | Redis (`GEO`) |
| :--- | :--- | :--- |
| **查询能力** | **极强**。支持多条件组合（如：`status='IDLE' AND location near ...`），支持复杂多边形。 | **弱**。只能查距离，不支持多条件过滤（通常需要取出 ID 后回 DB 再查属性）。 |
| **数据持久化** | **强**。可靠存储。 | **弱**。内存存储，需考虑 AOF/RDB。 |
| **性能** | **高**。但在超高并发写下不如 Redis。 | **极高**。纯内存操作。 |
| **适用场景** | 业务逻辑复杂（需筛选车型、状态、评分等），且数据量较大。 | 逻辑简单（只查 ID），追求极致 QPS。 |

**推荐方案**：
对于大多数物流/打车业务，**MongoDB 是最平衡的选择**。因为它能直接解决“找附近 **空闲的** **冷藏车**”这种复合查询需求，而 Redis GEO 只能解决“找附近的车”，后续还需要在应用层进行大量过滤。
