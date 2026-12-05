# CS336 作业汇总

[← 返回总览](../README.md)

五个作业贯穿整门课：先从零写出一个能训练的语言模型（A1），再让它跑得快（A2）、学会预测规模（A3）、准备好数据（A4），最后做后训练（A5）。每个作业仓库都包含说明 PDF、代码骨架和单元测试，用 `uv` 管理环境：

```sh
uv run pytest            # 初始状态下测试全部抛 NotImplementedError
# 在 tests/adapters.py 里把测试接到你的实现上
```

**仓库与版本对应关系**

- 2025 与 2026 共用同一组仓库（`assignment1-basics` 等）。`main` 已是 2026 版，**2025 版保存在标签 `spring2025`**，所以官网 2025 存档页上指向 `main` 的说明 PDF 链接现在已经失效，下表给的是可用的链接。
- 2024 是独立仓库（`spring2024-assignment1-basics` 等），内容已冻结。
- 下表链接都固定到具体提交或标签；本地离线版见各行的子模块路径，用 `./scripts/fetch.sh <年份> assignments` 拉取。

---

## A1 · Basics：分词器、Transformer、优化器，训练一个小 LM

**内容**（据 2026 说明 PDF 目录整理）

- BPE 分词器：Unicode 与编码、BPE 训练、编码 / 解码
- Transformer LM：Linear / Embedding 模块、Pre-Norm Transformer block、完整模型
- 除 `nn.Parameter`、容器类（`Module` 等）和 `torch.optim.Optimizer` 基类外，不能用 `torch.nn`、`torch.nn.functional`、`torch.optim` 里的现成实现
- 训练：交叉熵、SGD、AdamW、学习率调度、梯度裁剪
- 训练循环：data loader、checkpoint；文本生成与解码技巧
- 实验：TinyStories、消融与结构修改、OpenWebText、排行榜

**数据**：TinyStories、OpenWebText 抽样（下载命令见作业 README）

| 学期 | 说明 PDF | 代码 | 排行榜 | 子模块 |
|---|---|---|---|---|
| 2026 | [cs336_assignment1_basics.pdf](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) | [代码](https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712) | [assignment1-basics-leaderboard](https://github.com/stanford-cs336/assignment1-basics-leaderboard) | `official/assignments/spring2026/assignment1-basics` |
| 2025 | [cs336_spring2025_assignment1_basics.pdf](https://github.com/stanford-cs336/assignment1-basics/blob/spring2025/cs336_spring2025_assignment1_basics.pdf) | [代码](https://github.com/stanford-cs336/assignment1-basics/tree/spring2025) | 同上（2025–2026 共用） | `official/assignments/spring2025/assignment1-basics` |
| 2024 | [cs336_spring2024_assignment1_basics.pdf](https://github.com/stanford-cs336/spring2024-assignment1-basics/blob/dae79d035bf866a71d81a02b0c023980d537b16d/cs336_spring2024_assignment1_basics.pdf) | [代码](https://github.com/stanford-cs336/spring2024-assignment1-basics/tree/dae79d035bf866a71d81a02b0c023980d537b16d) | [spring2024-assignment1-basics-leaderboard](https://github.com/stanford-cs336/spring2024-assignment1-basics-leaderboard) | `official/assignments/spring2024/assignment1-basics` |

三届内容基本一致，2025 起加入「Linear / Embedding 基础模块」一节，并强调用 einsum 写高效批量计算。

---

## A2 · Systems：性能分析、FlashAttention-2、分布式训练

**内容**（2026）

- Profiling 与 benchmark
- 单卡显存：autograd 保存的中间量、activation checkpointing
- GPU kernel：用 Triton 实现 FlashAttention-2；对比 JIT 编译的注意力
- 分布式数据并行：单机通信 → 朴素 DDP → 改进版 DDP
- 优化器状态分片、FSDP
- 并行策略分析：通信原语，DP / FSDP / TP / 2D（FSDP + TP）
- 排行榜

| 学期 | 说明 PDF | 代码 | 排行榜 | 子模块 |
|---|---|---|---|---|
| 2026 | [cs336_assignment2_systems.pdf](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) | [代码](https://github.com/stanford-cs336/assignment2-systems/tree/ca8bc81a59b70516f7ebb2da4808daade877c736) | [assignment2-systems-leaderboard](https://github.com/stanford-cs336/assignment2-systems-leaderboard) | `official/assignments/spring2026/assignment2-systems` |
| 2025 | [cs336_spring2025_assignment2_systems.pdf](https://github.com/stanford-cs336/assignment2-systems/blob/spring2025/cs336_spring2025_assignment2_systems.pdf) | [代码](https://github.com/stanford-cs336/assignment2-systems/tree/spring2025) | 同上（2025–2026 共用） | `official/assignments/spring2025/assignment2-systems` |
| 2024 | [cs336_spring2024_assignment2_systems.pdf](https://github.com/stanford-cs336/spring2024-assignment2-systems/blob/6849ecb981c83e8a979b1ccca9a0e26949adcb9a/cs336_spring2024_assignment2_systems.pdf) | [代码](https://github.com/stanford-cs336/spring2024-assignment2-systems/tree/6849ecb981c83e8a979b1ccca9a0e26949adcb9a) | — | `official/assignments/spring2024/assignment2-systems` |

2024 版的核心 kernel 是融合 RMSNorm（含多机通信一节）；2025 起换成 FlashAttention-2；2026 新增单卡显存、FSDP 和并行策略分析。

---

## A3 · Scaling：通过训练 API 拟合 scaling law

**内容**（2026）：回顾 IsoFLOPs 方法；目标是为一次 48 B200 小时的训练找出计算最优的模型规模和超参。你不自己训练模型，而是在额外 12 B200 小时的预算内，向训练 API 提交超参（层数、宽度、头数、batch size、学习率、token 数等），由 API 返回验证集 loss，据此拟合 scaling law；排行榜。

> 训练 API 只对选课学生开放。非学生可以按作业 README 的「For non-students」部分，用 Modal 自行部署服务端（需要自付算力）。

| 学期 | 说明 PDF | 代码 | 子模块 |
|---|---|---|---|
| 2026 | [cs336_assignment3_scaling.pdf](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf) | [代码](https://github.com/stanford-cs336/assignment3-scaling/tree/03e9372992e913061b9e78b5cfcb62ad8a87de35) | `official/assignments/spring2026/assignment3-scaling` |
| 2025 | [cs336_spring2025_assignment3_scaling.pdf](https://github.com/stanford-cs336/assignment3-scaling/blob/spring2025/cs336_spring2025_assignment3_scaling.pdf) | [代码](https://github.com/stanford-cs336/assignment3-scaling/tree/spring2025) | `official/assignments/spring2025/assignment3-scaling` |
| 2024 | [cs336_spring2024_assignment3_scaling.pdf](https://github.com/stanford-cs336/spring2024-assignment3-scaling/blob/3f16a055d73e8626f1491c0548d7fb339703df15/cs336_spring2024_assignment3_scaling.pdf) | [代码](https://github.com/stanford-cs336/spring2024-assignment3-scaling/tree/3f16a055d73e8626f1491c0548d7fb339703df15) | `official/assignments/spring2024/assignment3-scaling` |

官网 2026 课程简介还提到要理解 Transformer 各组件的作用；说明 PDF 本身只有 scaling law 部分。

---

## A4 · Data：把 Common Crawl 变成预训练数据

**内容**（2026）

- 过滤 Common Crawl：HTML 转文本、语言识别、PII 脱敏、有害内容、质量规则、质量分类器
- 去重：精确行去重、MinHash + LSH 文档去重
- 用过滤后的数据训练一个 GPT-2 small 规模的模型（模型和训练流程不许改，只比数据），目标是在 Paloma 的 C4 100 domains 验证集上 perplexity 最低

| 学期 | 说明 PDF | 代码 | 排行榜 | 子模块 |
|---|---|---|---|---|
| 2026 | [cs336_assignment4_data.pdf](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) | [代码](https://github.com/stanford-cs336/assignment4-data/tree/0555bea66369872d912652debf10b115ca0688c8) | — | `official/assignments/spring2026/assignment4-data` |
| 2025 | [cs336_spring2025_assignment4_data.pdf](https://github.com/stanford-cs336/assignment4-data/blob/spring2025/cs336_spring2025_assignment4_data.pdf) | [代码](https://github.com/stanford-cs336/assignment4-data/tree/spring2025) | [assignment4-data-leaderboard](https://github.com/stanford-cs336/assignment4-data-leaderboard) | `official/assignments/spring2025/assignment4-data` |
| 2024 | [cs336_spring2024_assignment4_data.pdf](https://github.com/stanford-cs336/spring2024-assignment4-data/blob/a5cd5b75d2b6a17b96b6e1c3c7eb267bec8e1291/cs336_spring2024_assignment4_data.pdf) | [代码](https://github.com/stanford-cs336/spring2024-assignment4-data/tree/a5cd5b75d2b6a17b96b6e1c3c7eb267bec8e1291) | [spring2024-assignment4-data-leaderboard](https://github.com/stanford-cs336/spring2024-assignment4-data-leaderboard) | `official/assignments/spring2024/assignment4-data` |

三届结构相同。

---

## A5 · Alignment and Reasoning RL：后训练与推理 RL

**内容**（2026）

- 用 vLLM 推理；zero-shot / few-shot / CoT prompting 与评分函数
- 推导并实现 on-policy GRPO
- RL 算法变体：Dr. GRPO、rejection fine-tuning、MaxRL
- Off-policy RL：重要性重加权、PPO/GRPO 式裁剪、GSPO
- 自己设计一个策略梯度估计器

**可选 Part 2**：指令微调、安全对齐与 RLHF（DPO），评测 MMLU、GSM8K、AlpacaEval、SimpleSafetyTests

| 学期 | 说明 PDF | 可选 Part 2 | 代码 | 子模块 |
|---|---|---|---|---|
| 2026 | [cs336_spring2026_assignment5_alignment.pdf](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) | [supplement_safety_rlhf.pdf](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) | [代码](https://github.com/stanford-cs336/assignment5-alignment/tree/c2734a26308710949fe13226960a1e8cece94b7e) | `official/assignments/spring2026/assignment5-alignment` |
| 2025 | [cs336_spring2025_assignment5_alignment.pdf](https://github.com/stanford-cs336/assignment5-alignment/blob/spring2025/cs336_spring2025_assignment5_alignment.pdf) | [supplement_safety_rlhf.pdf](https://github.com/stanford-cs336/assignment5-alignment/blob/spring2025/cs336_spring2025_assignment5_supplement_safety_rlhf.pdf) | [代码](https://github.com/stanford-cs336/assignment5-alignment/tree/spring2025) | `official/assignments/spring2025/assignment5-alignment` |
| 2024 | [cs336_spring2024_assignment5_alignment.pdf](https://github.com/stanford-cs336/spring2024-assignment5-alignment/blob/fcbfe2b3b72cb9e5536b93ba12265d04b8ca4cca/cs336_spring2024_assignment5_alignment.pdf) | — | [代码](https://github.com/stanford-cs336/spring2024-assignment5-alignment/tree/fcbfe2b3b72cb9e5536b93ba12265d04b8ca4cca) | `official/assignments/spring2024/assignment5-alignment` |

这个作业每年变化最大：

- **2024**：指令微调 + DPO，评测 MMLU、GSM8K、AlpacaEval、SimpleSafetyTests（即后来的「可选 Part 2」）
- **2025**：转向数学推理，在 MATH 上做 SFT、expert iteration、GRPO，有 GRPO 排行榜
- **2026**：以 GRPO 为主线，增加 Dr. GRPO、MaxRL、off-policy 方法（GSPO 等）

> 官网 2026 课表上的「Optional Part 2」链接指向 `main` 上的 `cs336_spring2025_..._supplement_safety_rlhf.pdf`，这个文件已不在 `main` 上；上表给的是 2026 版补充材料。
