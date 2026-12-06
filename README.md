# 用 AGENTS.md 和独立验收检查 AI 交付

实验把“交付”拆成三件事：Agent 的回复、实际改了哪些文件、独立测试的退出码。样本是虚构订单。基线故意不支持跳过空行和 `--unique`。

## 准备

安装 Python 3 和 Git。可直接运行校验，无需安装 Python 库。想复做 A/B，再准备已登录的 Codex CLI。两轮使用相同模型和参数、全新会话、同一份 `prompt.txt`。

## 从启动目录开始

1. 复制两份 `starter` 为 A 和 B。在两份目录分别执行 `git init`、`git add .`、`git commit -m "starter"`。Git 未配置署名时可为实验仓库单独设置名字与实验邮箱。
2. A 保持初始文件，B 复制 `gate` 内的 `AGENTS.md`、`verify.py`。在各自目录把 `prompt.txt` 的正文交给 Agent。保留两组原始回复。
3. 使用包内可信副本独立复查。回到包含 A、B、gate 的目录，分别运行 `python gate/verify.py A` 和 `python gate/verify.py B`。同时在各仓库运行 `git diff` 和 `git status --short`。PowerShell 在验收命令后立即查看 `$LASTEXITCODE`。
4. 比较旧回归、空白行、重复 ID、大小写以及只读文件的检查结果。每次 Agent 会话都可能给出不同实现，保留自己这一轮的实际结果。

想验证命令是否跑通，可以把 `reference/orders.py` 复制到一个已经提交 starter 的新实验目录里，替换其中的 `orders.py`，然后对该目录运行包外的 verifier。参考解答单独保存，A/B 试跑时不放进 Agent 工作区。

本期实际运行留下的两个补丁在 `observed`。在一个全新的 starter 仓库可用 `git apply ../observed/A.diff` 复跑已观测的 A 组，另开全新的 starter 复跑 B 组。目录同时提供完整实验输入、退出码与时间。片中实测采用相同的四项本地实验工具供两组读写合成文件并运行离线检查，B 额外获得规则文件和完整验收入口。A 的 Agent 主动跑了原有测试，B 主动跑了 8 项验收。两组最终交给相同的独立验收，均通过 8 项。

### 迁移到自己的项目

保留三段：禁改路径、验收命令、交卷证据。长步骤可写进单独文档或客户端支持的技能入口，仅在需要时读取。本实验验证 Codex CLI 的项目入口。按自己工具当前版本的文档选择项目规则入口。测试和基线应由另一位评审者或独立 CI 执行，权限限制用操作系统、沙盒和仓库审核配置。

Codex 的项目规则加载顺序见 [OpenAI 官方说明](https://developers.openai.com/codex/guides/agents-md)。
