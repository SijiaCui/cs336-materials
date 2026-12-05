# 自学资源与课程信息

[← 返回总览](README.md)

以下内容整理自官网（以 2026 版为准，2025 版的不同之处单独注明）。

## 前置要求

- **熟练的 Python 与软件工程能力**：作业几乎不给脚手架，代码量比一般 AI 课程多一个数量级
- **深度学习与系统优化经验**：熟悉 PyTorch，了解内存层级等基本系统概念；课程很大一部分是让模型在多机多卡上高效运行
- **微积分、线性代数**（如 Stanford MATH 51、CME 100）：熟悉矩阵 / 向量记号与运算
- **概率统计**（如 CS 109）：概率、高斯分布、均值、标准差等
- **机器学习基础**（如 CS221、CS229、CS230、CS124、CS224N）

课程 5 学分，实现量很大，需要预留充足时间。

## 自学用 GPU

官网给出的云平台选项（2026-03-28 单张 B200 的公开价格，以各平台官网为准）：

| 平台 | 价格 | 说明 |
|---|---|---|
| [Modal](https://modal.com)（课程赞助方） | $6.25 / 小时 | 每月 $30 免费额度；只按实际计算计费，本地开发与大规模实验切换方便（[价格](https://modal.com/pricing)） |
| [Lambda](https://lambda.ai) | $6.69 / 小时 | [价格](https://lambda.ai/pricing) |
| [RunPod](https://www.runpod.io) | $4.99 / 小时 | [价格](https://www.runpod.io/pricing) |
| [Nebius](https://nebius.com/) | $5.50 / 小时（可抢占 $3.05） | [价格](https://nebius.com/prices) |
| [Together](https://www.together.ai/) | $7.49 / 小时 | 至少 8 卡，长期承诺更便宜（[价格](https://www.together.ai/pricing#gpu-clusters)） |

官方建议：先在 CPU 上把实现调对，再按作业建议的卡数上 GPU，用于训练（A1、A4、A5）或 GPU 算子 benchmark（A2）。

2025 官网列出的选项为 RunPod、Lambda Labs、Paperspace 和 Together。

## 课程政策（2026）

- **合作**：允许组成学习小组，但每人必须理解并独立完成、单独提交作业，并在作业开头写明小组成员。
- **AI 工具**：可以向 ChatGPT 等 LLM 询问底层编程问题或语言模型的高层概念问题，但**禁止直接用它解题**。官方强烈建议在 IDE 中关闭 AI 自动补全（如 Cursor Tab、GitHub Copilot），普通的函数名补全不受影响。详见[官方 AI 政策](https://docs.google.com/document/d/1SZAlExB1qAc9izHt54gwunNpjKE6wXb8Y7yA_e-baK8)。
- **现成代码**：网上有很多作业内容的现成实现，但作业说明是自包含的；除非说明中特别允许，不要参考任何现有代码。
- **提交**：通过 Gradescope 在截止前提交，可多次提交，只评最后一次；不完整也比不交好。
- **迟交**：每人共 6 个 late day，每个 late day 延长 24 小时，单个作业最多用 3 个。
- **成绩复议**：成绩发布后 3 天内在 Gradescope 提交。
- 遵守 [Stanford 荣誉准则](https://ed.stanford.edu/academics/masters-handbook/honor-code)。

## 课程团队

| 学期 | 讲师 | 助教 |
|---|---|---|
| 2026 | [Tatsunori Hashimoto](https://thashim.github.io/)、[Percy Liang](https://cs.stanford.edu/~pliang/) | [Herman Brunborg](https://brunborg.com)、[Marcel Rød](https://marcel.roed.me)、[Steven Cao](https://stevenxcao.github.io/) |
| 2025 | 同上 | [Neil Band](https://nband.github.io/)、[Marcel Rød](https://marcel.roed.me)、[Rohith Kuditipudi](https://web.stanford.edu/~rohithk/) |
| 2024 | 同上 | [Nelson Liu](https://cs.stanford.edu/~nfliu/)、[Gabriel Poesia](https://gpoesia.com/) |

官网页眉列出的相关机构：[Stanford NLP Group](https://nlp.stanford.edu/)、[CRFM](https://crfm.stanford.edu)。算力赞助方：2026 年为 Modal，2024、2025 年为 Together AI。

## 官方链接

- 课程主页：<https://cs336.stanford.edu/>（存档：[2025](https://cs336.stanford.edu/spring2025/)、[2024](https://cs336.stanford.edu/spring2024/)）
- GitHub 组织：<https://github.com/stanford-cs336>（官网源码：[stanford-cs336.github.io](https://github.com/stanford-cs336/stanford-cs336.github.io)）
- 录像：[2026 播放列表](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)、[2025 播放列表](https://www.youtube.com/playlist?list=PLoROMvodv4rOY23Y0BoGoBGgQ1zmU_MT_)
