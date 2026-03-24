# 玩转 GitHub 操作指南

这份指南面向从入门到进阶的学习者，帮助你建立一套可复用、可协作、可展示的 GitHub 实战工作流。

## 1. 先建立正确认知

- Git 是版本控制工具，GitHub 是基于 Git 的协作平台。
- 本地仓库负责开发，远程仓库负责协作、备份、审查与发布。
- 核心对象关系：`工作区 -> 暂存区 -> 本地仓库 -> 远程仓库`。

## 2. 环境准备

### 2.1 安装与身份配置

```bash
git --version
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
git config --global init.defaultBranch main
```

### 2.2 推荐 SSH 连接 GitHub

```bash
ssh-keygen -t ed25519 -C "你的邮箱"
cat ~/.ssh/id_ed25519.pub
```

将公钥添加到 GitHub：`Settings -> SSH and GPG keys -> New SSH key`。

验证连接：

```bash
ssh -T git@github.com
```

## 3. 日常开发的标准流程

### 3.1 克隆仓库并创建功能分支

```bash
git clone git@github.com:你的用户名/你的仓库.git
cd 你的仓库
git checkout -b feature/login-page
```

### 3.2 小步提交

```bash
git status
git add .
git commit -m "feat: 完成登录页基础结构"
```

建议每次提交只做一件事，提交信息采用 `type: 描述` 结构：

- feat: 新功能
- fix: 修复问题
- docs: 文档更新
- refactor: 重构
- test: 测试相关
- chore: 构建或工具类调整

### 3.3 同步远程并推送分支

```bash
git fetch origin
git rebase origin/main
git push -u origin feature/login-page
```

## 4. Pull Request 协作规范

### 4.1 提交 PR 前自检

- 代码可运行，核心功能可复现。
- 本地测试通过，必要的截图或日志齐全。
- 涉及接口变更时补充说明和兼容策略。

### 4.2 PR 描述模板

- 变更目的：为什么改
- 主要改动：改了什么
- 验证方式：怎么验证
- 风险与回滚：可能影响与回退方案

### 4.3 Code Review 高效做法

- 提交者：拆小 PR，降低审查成本。
- 审查者：指出问题同时给可执行建议。
- 讨论后统一结论，避免长期悬而未决。

## 5. 分支管理建议

推荐简单可执行的分支模型：

- `main`：稳定可发布代码
- `develop`：日常集成分支（可选）
- `feature/*`：功能开发
- `fix/*`：线上缺陷修复
- `release/*`：发布准备（可选）

保护策略建议：

- 开启 `main` 分支保护
- 禁止直接 push 到 `main`
- 必须通过 PR 合并
- 必须通过 CI 检查

## 6. 常用命令速查

```bash
git log --oneline --graph --decorate --all
git diff
git checkout -b feature/xxx
git branch -a
git pull --rebase
git stash
git stash pop
git reset --soft HEAD~1
git revert <commit_id>
```

## 7. 冲突处理实战流程

```bash
git fetch origin
git rebase origin/main
```

出现冲突后：

1. 打开冲突文件手动选择保留内容
2. `git add 冲突文件`
3. `git rebase --continue`
4. 全部完成后 `git push --force-with-lease`

`--force-with-lease` 比 `--force` 更安全，能避免覆盖他人新提交。

## 8. Issue、Project、Milestone 使用技巧

- Issue：记录需求、缺陷、任务，统一问题入口。
- Label：按类型和优先级分类，例如 `bug`、`enhancement`、`P1`。
- Milestone：按版本聚合任务，追踪版本交付。
- Project：看板管理开发状态（To do / In progress / Done）。

建议建立基本模板：

- Bug 模板
- Feature 模板
- PR 模板

## 9. GitHub Actions 自动化入门

核心目标：每次提交都自动完成“检查 + 测试”。

最小实践：

1. Push 或 PR 触发工作流
2. 安装依赖
3. 执行 lint、typecheck、test
4. 失败即阻止合并

这样可以显著减少“合并后才发现问题”的情况。

## 10. 开源参与与个人品牌建设

### 10.1 高质量主页

- 维护个人简介 README
- 固定置顶 4-6 个代表项目
- 每个项目写清：目标、技术栈、运行方式、截图、Roadmap

### 10.2 开源贡献路径

1. 找 `good first issue`
2. Fork 项目并新建分支
3. 提交 PR 并清晰描述
4. 根据 review 持续迭代

### 10.3 作品集思路

- 学习型项目：体现持续输入
- 实战型项目：体现工程能力
- 复盘型文档：体现总结与表达能力

## 11. 常见误区

- 直接在 main 开发并频繁提交
- 一次 PR 改动过大
- 提交信息含糊，如“修改一下”
- 不写文档，导致项目不可复现
- 忽视 CI，靠人工检查

## 12. 30 天学习计划

### 第 1 周：基础与命令

- 完成账号、SSH、仓库创建
- 掌握 add/commit/push/pull/rebase
- 完成 20 次规范提交

### 第 2 周：协作与 PR

- 与朋友或同事完成至少 5 次 PR 协作
- 练习代码审查意见沟通
- 建立 Issue 与 PR 模板

### 第 3 周：自动化与规范

- 配置 1 套 GitHub Actions
- 开启分支保护规则
- 建立 Label + Milestone 管理机制

### 第 4 周：开源与展示

- 完成 1 次开源项目真实贡献
- 优化个人主页与项目 README
- 输出 1 篇 GitHub 工作流复盘

---

如果你按这套流程执行，一个月后通常可以达到“独立协作开发 + 规范交付 + 基础开源贡献”的水平。
