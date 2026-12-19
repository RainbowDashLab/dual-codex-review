# 双 Codex 交叉验收 · Dual Codex Review

一个对话写代码，另一个独立找反例。你根据证据决定能否交付。<br>
One chat builds the fix. A second chat looks for counterexamples independently. You decide whether to ship.

**[下载工作流 · Download ZIP](https://github.com/3048213527-collab/dual-codex-review/archive/refs/heads/main.zip)** · [中文教程](docs/GUIDE.md) · [English guide](docs/GUIDE.en.md)

> 研发端测到了 23:59:59。审查端问，23:59:59.500 的订单呢？<br>
> The builder tested 23:59:59. The reviewer asked, “What happens to an order at 23:59:59.500?”<br>
> [漏单案例](docs/EXAMPLE.md) · [Worked example](docs/EXAMPLE.en.md)

| 第一次交接 · First handoff | 中文 | English |
| --- | --- | --- |
| 1. 把同一份目标和限制交给双方。<br>Give both chats the same goal and limits. | [任务卡](TASK.md) | [Task card](TASK.en.md) |
| 2. A 实现并自测，B 先独立写反例。<br>A builds and tests. B drafts independent cases before seeing A’s report. | [研发](BUILD.md) · [审查](REVIEW.md) | [Build](BUILD.en.md) · [Review](REVIEW.en.md) |
| 3. 固定版本，交给 B 复核。<br>Freeze the candidate and hand it to B. | [验收表](REPORT.md) · [版本核对](docs/TOOLS.md) | [Report](REPORT.en.md) · [Version check](docs/TOOLS.en.md) |

**v0.2** · 手动交接，无需服务，两个对话不会自动通信。<br>
Manual handoff. No service to install. The chats do not communicate automatically.

[更新记录](CHANGELOG.md) · [Changelog](CHANGELOG.en.md) · [单对话方案 · One-chat workflow](https://github.com/3048213527-collab/evidence-led-engineering) · [作者主页 · Profile](https://github.com/3048213527-collab)
