# Coding-Agent 学习路线

> 目标：约 13 周、每天 1 小时，按 MewCode 文档的 15 章和实现架构，做出一个功能完整度尽量高的终端 Coding Agent。
> 项目代码独立实现；MewCode 作为参考实现和学习资料。

## 基本原则

- 按 MewCode 章节顺序推进，覆盖全部 15 章。
- 目标不是最小 demo：六个核心工具、交互式 REPL、Textual TUI、权限、上下文、子代理等都要做。
- 提示词统一使用中文（system prompt、工具描述、模型可见的错误文案）。
- 每章流程：讲原理 → 对照 MewCode 源码/调用链 → 实现 → 测试 → 3 个验收问题。
- 课程代码由 AI 生成大部分；用户手写/修改少量关键机制，并负责跑通和理解。
- 不直接复制 MewCode / DeerFlow 的源码；参考其设计并独立实现。
- 每次完成一个阶段后提交 Git，commit message 用英文。
- 每个 session 开始前先读本文件。

## 当前进度（2026-12-17）

- Day 1：第 2 章，OpenAI 兼容流式调用跑通。
- Day 2：`read_file` 工具 + 非流式 Agent 循环跑通。
- Day 3：`write_file` 工具 + 人工审批跑通；提交 `c0333f9`。
- 第 3 章：进行中；目前只有 read_file / write_file，缺 Tool 抽象、Pydantic 参数模型、ToolResult、ToolRegistry、EditFile、Bash、Glob、Grep。
- 第 4 章：进行中；目前是非流式循环，缺流式 tool_calls 和交互式终端。
- 第 5 章：未开始。
- 第 6 章：只有最小审批；完整权限系统未做。
- 第 7–15 章：未开始。
- 交互形态：当前为一次性 CLI；目标第 2 周先做交互式 REPL，第 12 周做 Textual TUI。

## 核心工具清单

MewCode `create_default_registry` 注册的第 3 章核心工具（6 个）：

- ReadFile
- WriteFile
- EditFile
- Bash
- Glob
- Grep

后续章节加入的工具：

- Agent、AskUserQuestion、ExitPlanMode
- TaskCreate、TaskGet、TaskList、TaskUpdate、TaskStop
- SendMessage、TeamCreate、TeamDelete
- EnterWorktree、ExitWorktree
- ToolSearch、mcp_call
- LoadSkill、InstallSkill
- SyntheticOutput

## 13 周路线

| 周 | 章节 | 重点与产出 |
|---|---|---|
| 1 | 第 3 章 | Tool 基类、Pydantic 参数模型、ToolResult、ToolRegistry、异步 execute；补齐 6 个核心工具 |
| 2 | 第 4 章 | 流式 tool_calls、事件式 Agent 循环；CLI 改为交互式 REPL |
| 3 | 第 5、6 章 | System Prompt 设计；权限模式、规则引擎、路径沙箱、危险命令检测 |
| 4 | 第 7 章 | MCP 客户端、工具发现与动态注入、加载策略 |
| 5 | 第 8 章 | 上下文管理、token 估算、自动压缩、工具结果溢写与回读 |
| 6 | 第 9 章 | 记忆系统：会话/跨会话、提取与召回 |
| 7 | 第 10、11 章 | Slash Command 命令框架；Skill 系统 |
| 8 | 第 12 章 | Hook 生命周期钩子与自动化 |
| 9 | 第 13 章 | SubAgent、task 工具、上下文隔离、超时与回传 |
| 10 | 第 14 章 | Git worktree 管理、会话隔离与清理 |
| 11 | 第 15 章 | Agent Teams：coordinator、mailbox、共享任务 |
| 12 | 交互升级 | Textual TUI：消息区、工具调用展示、状态栏、交互细节 |
| 13 | 收尾 | 测试、评测集、README/架构图、演示、简历与面试题；缓冲 |

> 说明：MewCode 文档章节之外的功能（remote Web、OS 级沙箱、crashlog、文件历史回退等）作为加分项，不阻塞 15 章主线；Textual TUI 是主线交付物。

## 下一步

从第 3 章开始：先把现有工具重构成 Tool 基类 + Pydantic 参数 + ToolResult + ToolRegistry + 异步 execute，再补 EditFile、Bash、Glob、Grep。
