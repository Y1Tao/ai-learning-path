# Java 性能调优专题面试题及参考答案

> **适用对象**：高级 Java 开发工程师、系统架构师
> **核心维度**：JVM 原理与调优、故障排查 (Troubleshooting)、并发性能、代码级优化、工具实战

---

## 一、 JVM 深入与 GC 调优

### 1. 生产环境 JVM 参数配置策略
**问题**：新上线一个 Spring Boot 微服务（如订单服务），预计 QPS 2000，4核 8G 内存。你会如何设置 JVM 参数？依据是什么？

**参考回答**：
*   **内存分配**：不要将 8G 全部给堆。操作系统、元空间、线程栈都需要内存。建议堆内存（Heap）设为物理内存的 60%-70%（如 4GB - 5GB）。
*   **堆大小固定**：设置 `-Xms` 等于 `-Xmx`，避免 JVM 在运行过程中动态扩容和收缩带来的性能抖动。
*   **元空间**：设置 `-XX:MetaspaceSize` 和 `-XX:MaxMetaspaceSize` 相等（如 256M），防止元空间扩容引发 Full GC。
*   **GC 选择**：
    *   JDK 8：默认 Parallel GC，但为了低延迟，通常手动开启 **G1** (`-XX:+UseG1GC`)。
    *   JDK 11/17：默认 G1。
    *   JDK 21：可尝试 **ZGC** (`-XX:+UseZGC`) 追求极致低延迟。
*   **OOM 处理**：必须配置 `-XX:+HeapDumpOnOutOfMemoryError` 和 `-XX:HeapDumpPath=/data/logs/dump`，以便保留现场。
*   **示例参数**：
    ```bash
    java -Xms4g -Xmx4g -XX:MetaspaceSize=256m -XX:MaxMetaspaceSize=256m \
         -XX:+UseG1GC -XX:MaxGCPauseMillis=200 \
         -XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/logs/ \
         -jar app.jar
    ```

### 2. G1 垃圾收集器调优
**问题**：G1 收集器的核心参数 `-XX:MaxGCPauseMillis` 是如何工作的？是不是设置得越小越好？如果 G1 频繁发生 Full GC，可能的原因有哪些？

**参考回答**：
*   **MaxGCPauseMillis**：这是 G1 的软目标（默认 200ms）。G1 会根据历史回收耗时数据，预测为了达到这个目标，本次应该回收多少个 Region（CSet）。
*   **越小越好？**：不是。如果设置太小（如 50ms），G1 为了达标，每次只能回收很少的 Region，导致回收速度赶不上分配速度，最终堆积导致 Full GC，适得其反。
*   **G1 退化为 Full GC 的原因**：
    1.  **大对象分配（Humongous Allocation）**：超过 Region 大小 50% 的对象直接进老年代。如果 Region 太小（默认堆的 1/2048），会导致频繁的大对象分配失败。-> *解决：增大 `-XX:G1HeapRegionSize`*。
    2.  **晋升失败（Promotion Failure）**：老年代空间不足，Survivor 区的对象无法晋升。-> *解决：增大堆内存，或降低触发 Mixed GC 的阈值 `-XX:InitiatingHeapOccupancyPercent` (默认 45%)*。

### 3. TLAB (Thread Local Allocation Buffer)
**问题**：解释一下 TLAB 的原理及其对性能的提升作用。

**参考回答**：
*   **原理**：堆内存是线程共享的，多线程并发分配对象时需要加锁（CAS），开销大。JVM 在 Eden 区为每个线程预先分配了一小块私有内存（TLAB）。
*   **性能提升**：线程在自己的 TLAB 上分配对象时**无需加锁**，效率极高（指针碰撞）。只有 TLAB 用完申请新的 TLAB 时才需要同步。

---

## 二、 故障排查与诊断 (Troubleshooting)

### 4. CPU 100% 排查实战
**问题**：线上 Linux 服务器 CPU 突然飙升到 100%，应用响应极慢。请描述你的排查步骤。

**参考回答**：
1.  **定位进程**：`top -c` 找到 CPU 占用最高的 Java 进程 ID (PID)。
2.  **定位线程**：`top -H -p <PID>` 查看该进程下哪个线程（TID）占用 CPU 最高。
3.  **转换进制**：将 TID 转换为 16 进制（`printf "%x\n" <TID>`）。
4.  **导出堆栈**：`jstack <PID> > dump.log` 或直接 `jstack <PID> | grep -A 20 <16进制TID>`。
5.  **分析代码**：
    *   如果是 `RUNNABLE` 状态：通常是死循环、复杂算法、正则回溯或频繁 GC。
    *   如果是 `WAITING` 状态：可能是锁竞争激烈。
    *   如果看到 `VM Thread`：说明在进行 Full GC。

### 5. 内存泄漏 (Memory Leak) 排查
**问题**：系统运行一段时间后频繁 OOM，重启后恢复，过几天又 OOM。如何排查内存泄漏？

**参考回答**：
1.  **获取 Dump**：等待 OOM 自动生成 Dump 文件，或使用 `jmap -dump:format=b,file=heap.bin <PID>` 手动导出。
2.  **工具分析**：使用 **MAT (Memory Analyzer Tool)** 或 **VisualVM** 加载 Dump 文件。
3.  **核心步骤**：
    *   查看 **Histogram**：哪些类的实例数量异常多？
    *   查看 **Dominator Tree**（支配树）：哪个对象持有了大量内存（Retained Heap）？
    *   **GC Roots 分析**：找到泄漏对象是被谁引用的（Path to GC Roots）。通常是 `static` 集合、未关闭的 `ThreadLocal`、监听器列表等。

### 6. 线上服务突然变慢
**问题**：用户反馈接口响应变慢，但 CPU 和内存指标都正常。可能的原因有哪些？如何排查？

**参考回答**：
*   **可能原因**：
    1.  **外部依赖慢**：数据库慢查询、下游微服务超时、Redis 延迟。
    2.  **线程池满**：任务在队列中积压等待。
    3.  **锁竞争**：大量线程 Blocked 在某个锁上。
    4.  **网络问题**：丢包、带宽打满。
*   **排查工具**：
    *   **Arthas**：`trace` 命令跟踪方法调用链路，精准定位哪个子调用耗时最长。
    *   **SkyWalking/Zipkin**：查看分布式链路追踪，判断是自身慢还是下游慢。
    *   **DB 慢日志**：检查是否有慢 SQL。

---

## 三、 代码级性能优化

### 7. 字符串优化
**问题**：`String`, `StringBuilder`, `StringBuffer` 的区别？在循环中使用 `String +` 拼接会有什么性能问题？

**参考回答**：
*   **String**：不可变，线程安全。
*   **StringBuilder**：可变，非线程安全，性能最高。
*   **StringBuffer**：可变，线程安全（方法加了 synchronized），性能较差。
*   **循环拼接问题**：
    ```java
    String s = "";
    for(int i=0; i<100; i++) { s += i; }
    ```
    JDK 8 中，每次循环都会创建一个新的 `StringBuilder` 对象并调用 `toString()`，产生大量临时对象，给 GC 带来压力。应手动在循环外创建 `StringBuilder`。
    *(注：JDK 9+ 的 `StringConcatFactory` 使用 `invokedynamic` 做了一定优化，但手动 `StringBuilder` 仍是最佳实践)*。

### 8. 集合优化 (HashMap)
**问题**：`HashMap` 的扩容机制（Rehash）对性能有什么影响？如何避免？

**参考回答**：
*   **影响**：当元素数量超过 `Capacity * LoadFactor` (默认 0.75) 时，会触发扩容（大小翻倍）。扩容需要重新计算所有 Key 的 Hash 值并重新插入，非常消耗 CPU。
*   **优化**：如果预知数据量（如 1000 个），在初始化时直接指定容量：`new HashMap<>(1334)`（1000 / 0.75 + 1），避免运行期间扩容。

### 9. 并发工具类选择
**问题**：高并发场景下，统计接口访问次数（Counter）。使用 `AtomicLong` 还是 `LongAdder`？为什么？

**参考回答**：
*   **推荐 LongAdder**。
*   **原因**：
    *   `AtomicLong` 使用 CAS 更新。在高度竞争下，大量线程 CAS 失败并自旋，空耗 CPU。
    *   `LongAdder` 采用**分段锁**思想（Cell 数组），将热点分散到多个 Cell 上，最后取值时求和。大大减少了 CAS 失败的概率，吞吐量更高。

---

## 四、 工具实战 (Arthas)

### 10. Arthas 常用命令
**问题**：你用过 Arthas 吗？如何用它来动态修改生产环境的日志级别？如何查看某个方法的入参和返回值？

**参考回答**：
*   **动态修改日志**：
    1.  `logger`：查看所有 Logger 信息。
    2.  `logger --name com.example.dao --level debug`：无需重启，直接开启 Debug 日志排查 SQL 问题。
*   **查看参数/返回值**：
    *   `watch com.example.Controller method "{params, returnObj, throwExp}" -x 2`
*   **性能分析**：
    *   `trace`：统计方法内部调用路径的耗时，找出性能瓶颈。
    *   `dashboard`：实时看板，看线程、内存、GC。
