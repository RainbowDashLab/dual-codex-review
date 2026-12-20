# 双 Codex 交叉验收 · Dual Codex Review

一个对话写代码，另一个独立找反例。你根据证据决定能否交付。<br>
One chat builds the fix. A second chat looks for counterexamples independently. You decide whether to ship.

**[下载工作流 · Download ZIP](https://github.com/RainbowDashLab/dual-codex-review/archive/refs/heads/main.zip)** · [中文教程](docs/GUIDE.md) · [English guide](docs/GUIDE.en.md)

> 研发端测到了 23:59:59。审查端问，23:59:59.500 的订单呢？<br>
> The builder tested 23:59:59. The reviewer asked, “What happens to an order at 23:59:59.500?”<br>
> [漏单案例](docs/EXAMPLE.md) · [Worked example](docs/EXAMPLE.en.md)

| 第一次交接 · First handoff | 中文 | English |
| --- | --- | --- |
| 1. 把同一份目标和限制交给双方。<br>Give both chats the same goal and limits. | [任务卡](TASK.md) | [Task card](TASK.en.md) |
| 2. A 实现并自测，B 先独立写反例。<br>A builds and tests. B drafts independent cases before seeing A’s report. | [研发](BUILD.md) · [审查](REVIEW.md) | [Build](BUILD.en.md) · [Review](REVIEW.en.md) |
| 3. 固定版本，交给 B 复核。<br>Freeze the candidate and hand it to B. | [验收表](REPORT.md) · [版本核对](docs/TOOLS.md) | [Report](REPORT.en.md) · [Version check](docs/TOOLS.en.md) |

**v0.4** · [多阶段交接](docs/HANDOFF.md) · [Stage handoffs](docs/HANDOFF.en.md)<br>
默认手动交接，重要消息先预览，获授权后可在支持的环境中转交。<br>Manual by default. Preview important messages and relay them only with permission where supported.

[更新记录](CHANGELOG.md) · [Changelog](CHANGELOG.en.md) · [单对话方案 · One-chat workflow](https://github.com/RainbowDashLab/evidence-led-engineering) · [作者主页 · Profile](https://github.com/RainbowDashLab)
