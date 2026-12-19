# 双 Codex 交叉验收

开两个独立对话。一个写代码，另一个专门找它没想到的情况。你看结果，决定能不能交付。

**[下载完整工作流](https://github.com/3048213527-collab/dual-codex-review/archive/refs/heads/main.zip)** · [看一个漏单案例](docs/EXAMPLE.md) · [详细教程](docs/GUIDE.md)

## 三步试一次

1. **你定目标。** 填一张 [任务卡](TASK.md)，交给两个对话。
2. **分头工作。** 把 [研发指令](BUILD.md) 给 A，把 [审查指令](REVIEW.md) 给 B。先让 B 独立想反例，再给它看 A 的报告。
3. **你来验收。** 把 A 交付的固定版本交给 B，按 [验收表](REPORT.md) 核对。发现问题就把复现步骤发回 A。

> **为什么要分开？** A 测到当天 23:59:59，认为订单都查到了。B 多问了一句，23:59:59.500 下的订单呢？

**v0.1** 由你手动交接，无需安装服务，两个对话不会自动通信。[查看更新](CHANGELOG.md)

[核对文件版本](docs/TOOLS.md) · [只用一个 AI？](https://github.com/3048213527-collab/evidence-led-engineering)

[← 返回作者主页](https://github.com/3048213527-collab)
