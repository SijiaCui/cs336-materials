# CS336 Spring 2026

> 官方页面：<https://cs336.stanford.edu/>　·　讲师 Tatsunori Hashimoto、Percy Liang；助教 Herman Brunborg、Marcel Rød、Steven Cao  
> 时间地点：2026-03-30 – 06-03，周一/周三 15:00–16:20，Skilling Auditorium

[← 返回总览](../README.md)　·　[作业详情](../assignments/README.md)

## 资源

- 讲义仓库：[stanford-cs336/lectures](https://github.com/stanford-cs336/lectures/tree/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e)（本仓库子模块 `official/lectures/spring2026`，拉取：`./scripts/fetch.sh 2026 lectures`）
- 课程录像：[YouTube 播放列表](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)（Stanford Online）
- 「交互讲义」是 Percy 的可执行讲义（Python 代码逐步执行的轨迹），在浏览器里打开；「幻灯片 PDF」是 Tatsu 的讲义

## 课表

| # | 日期 | 主题 | 讲师 | 讲义 | 要点 | 作业 |
|---|---|---|---|---|---|---|
| 1 | 3/30 周一 | Overview, tokenization | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_01) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_01.py) | 课程动机与 LM 现状、课程大纲；分词：字符 / 字节 / 词级分词器，BPE 训练 | **A1 发布**：[代码](https://github.com/stanford-cs336/assignment1-basics/tree/a158843b20107949f1a8d7df1b05cd33b9166712) · [说明 PDF](https://github.com/stanford-cs336/assignment1-basics/blob/a158843b20107949f1a8d7df1b05cd33b9166712/cs336_assignment1_basics.pdf) |
| 2 | 4/1 周三 | PyTorch (einops), resource accounting (FLOPs, memory, arithmetic intensity) | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_02) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_02.py) · [录课版](https://cs336.stanford.edu/lectures/?trace=lecture_02_recording) | 张量与内存、GPU 上的张量、einops（einsum / reduce / rearrange）、矩阵乘 FLOPs、算术强度、反向传播 FLOPs、优化器与训练循环 |  |
| 3 | 4/6 周一 | Architectures, hyperparameters | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_03.pdf) | Pre/Post-Norm、RMSNorm、门控激活（*GLU）、并行层、RoPE；FFN 倍数 / 头数 / 宽深比 / 词表等超参共识；z-loss、QK-Norm、logit soft-capping；GQA/MQA、滑动窗口与交错注意力 |  |
| 4 | 4/8 周三 | Attention alternatives and mixture of experts | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_04.pdf) | 线性注意力、Mamba-2、Gated DeltaNet、混合架构、DeepSeek 稀疏注意力（DSA）；MoE 路由（Top-K）、负载均衡损失与 DeepSeek v3 无辅助损失均衡、稳定性、upcycling、DeepSeek MoE v1–v3 |  |
| 5 | 4/13 周一 | GPUs, TPUs | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_05.pdf) | GPU 执行模型与内存层级、TPU；低精度（MXFP8）、算子融合、重计算、访存合并、tiling、wave quantization；推导 FlashAttention 前向 |  |
| 6 | 4/15 周三 | Kernels, Triton | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_06) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_06.py) | GPU 回顾、benchmark 与 profiling、GeLU 朴素 / 内置 / 编译版对比；Triton 入门：GeLU、softmax、行求和、matmul+ReLU kernel | A1 截止<br>**A2 发布**：[代码](https://github.com/stanford-cs336/assignment2-systems/tree/ca8bc81a59b70516f7ebb2da4808daade877c736) · [说明 PDF](https://github.com/stanford-cs336/assignment2-systems/blob/ca8bc81a59b70516f7ebb2da4808daade877c736/cs336_assignment2_systems.pdf) |
| 7 | 4/20 周一 | Parallelism | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_07) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_07.py) | 集合通信、硬件互联、torch.distributed；用代码实现数据并行、张量并行、流水线并行 |  |
| 8 | 4/22 周三 | Parallelism | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_08.pdf) | 集合通信原语、TPU vs GPU 互联；ZeRO 1/2/3（FSDP）、流水线并行与 zero-bubble、张量并行、序列并行、专家并行；3D/4D 并行及 DeepSeek、Llama 3、Qwen 3 等模型的并行配置 |  |
| 9 | 4/27 周一 | Scaling laws | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_09.pdf) | 数据 scaling law 的历史与理论；架构、优化器、深宽、临界 batch size、muP 的缩放规律；Chinchilla 三种拟合方法（IsoFLOPs 等） |  |
| 10 | 4/29 周三 | Inference | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_10) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_10.py) | 推理的算术强度、吞吐与延迟；KV cache 压缩、量化、剪枝；speculative sampling | A2 截止<br>**A3 发布**：[代码](https://github.com/stanford-cs336/assignment3-scaling/tree/03e9372992e913061b9e78b5cfcb62ad8a87de35) · [说明 PDF](https://github.com/stanford-cs336/assignment3-scaling/blob/03e9372992e913061b9e78b5cfcb62ad8a87de35/cs336_assignment3_scaling.pdf) |
| 11 | 5/4 周一 | Scaling laws | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_11.pdf) | 公开缩放配方：MiniCPM（muP、WSD 学习率）、DeepSeek、Qwen、Kimi K2、Llama 3、MiniMax-01；StepFun 的 LR/batch 网格研究、Muon；muP 推导及其鲁棒性 |  |
| 12 | 5/6 周三 | Evaluation | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_12) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_12.py) | perplexity；考试类、对话类、agent、纯推理、安全基准；评测的真实性与有效性 | A3 截止<br>**A4 发布**：[代码](https://github.com/stanford-cs336/assignment4-data/tree/0555bea66369872d912652debf10b115ca0688c8) · [说明 PDF](https://github.com/stanford-cs336/assignment4-data/blob/0555bea66369872d912652debf10b115ca0688c8/cs336_assignment4_data.pdf) |
| 13 | 5/11 周一 | Data (sources, datasets) | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_13) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_13.py) | 原始数据源（Common Crawl、Wikipedia、GitHub、arXiv）与版权；从 BERT、GPT-2 WebText、CCNet、C4、GPT-3、The Pile、Gopher 到近期预训练数据集 |  |
| 14 | 5/13 周三 | Data (filtering, deduplication, mixing, synthetic data) | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_14) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_14.py) | 文本转换、过滤、去重、数据配比、后训练数据 |  |
| 15 | 5/18 周一 | Mid/post-training (SFT/RLHF) | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_15.pdf) | SFT 数据（FLAN、Alpaca、OpenAssistant 等）及风格、事实性、安全；midtraining；RLHF 数据与标注；PPO、DPO 推导与变体；过优化与 mode collapse |  |
| 16 | 5/20 周三 | Post-training - RLVR | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_16.pdf) | PPO 实现细节（GAE、reward shaping）；GRPO 及其长度偏差；案例：DeepSeek R1、Kimi K1.5、Qwen 3（含 agentic RL） | A4 截止<br>**A5 发布**：[代码](https://github.com/stanford-cs336/assignment5-alignment/tree/c2734a26308710949fe13226960a1e8cece94b7e) · [说明 PDF](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_alignment.pdf) · [可选 Part 2](https://github.com/stanford-cs336/assignment5-alignment/blob/c2734a26308710949fe13226960a1e8cece94b7e/cs336_spring2026_assignment5_supplement_safety_rlhf.pdf) |
|  | 5/25 周一 | No class (Memorial Day) |  |  |  |  |
| 17 | 5/27 周三 | Alignment - multimodality | Percy | [交互讲义](https://cs336.stanford.edu/lectures/?trace=lecture_17) · [源码](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_17.py) | CLIP、SigLIP、LLaVA / LLaVA-OneVision、Qwen-VL / Qwen2-VL / Qwen3-VL、Chameleon |  |
| 18 | 6/1 周一 | Guest lecture: Daniel Selsam |  |  |  |  |
| 19 | 6/3 周三 | Guest lecture: Dan Fu |  |  |  | A5 截止 |

---

*本页由 `scripts/build_pages.py` 根据官网源码解析结果（`data/schedule-2026.json`）生成；链接已固定到具体提交或标签，官方仓库日后更新也不会失效。*
