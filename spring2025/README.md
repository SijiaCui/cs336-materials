# CS336 Spring 2025

> 官方页面：<https://cs336.stanford.edu/spring2025/>　·　讲师 Tatsunori Hashimoto、Percy Liang；助教 Neil Band、Marcel Rød、Rohith Kuditipudi  
> 时间地点：2025-04-01 – 06-06，周二/周四 15:00–16:20，NVIDIA Auditorium

[← 返回总览](../README.md)　·　[作业详情](../assignments/README.md)

## 资源

- 讲义仓库：[stanford-cs336/spring2025-lectures](https://github.com/stanford-cs336/spring2025-lectures/tree/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b)（本仓库子模块 `official/lectures/spring2025`，拉取：`./scripts/fetch.sh 2025 lectures`）
- 课程录像：[YouTube 播放列表](https://www.youtube.com/playlist?list=PLoROMvodv4rOY23Y0BoGoBGgQ1zmU_MT_)（Stanford Online）
- 「交互讲义」是 Percy 的可执行讲义（Python 代码逐步执行的轨迹），在浏览器里打开；「幻灯片 PDF」是 Tatsu 的讲义

## 课表

| # | 日期 | 主题 | 讲师 | 讲义 | 要点 | 作业 |
|---|---|---|---|---|---|---|
| 1 | 4/1 周二 | Overview, tokenization | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_01.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_01.py) | 课程动机、LM 现状、课程组成；分词：字符 / 字节 / 词级分词器，BPE | **A1 发布**：[代码](https://github.com/stanford-cs336/assignment1-basics/tree/spring2025) · [说明 PDF](https://github.com/stanford-cs336/assignment1-basics/blob/spring2025/cs336_spring2025_assignment1_basics.pdf) · [排行榜](https://github.com/stanford-cs336/spring2025-assignment1-basics-leaderboard/tree/master) |
| 2 | 4/3 周四 | PyTorch, resource accounting | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_02.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_02.py) | 张量与内存、einops 与 jaxtyping、矩阵乘 FLOPs、梯度 FLOPs、模型参数、优化器与训练循环 |  |
| 3 | 4/8 周二 | Architectures, hyperparameters | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%203%20-%20architecture.pdf) | Pre/Post-Norm、RMSNorm、*GLU、并行层、RoPE；超参共识；z-loss、QK-Norm；GQA/MQA、滑动窗口注意力 |  |
| 4 | 4/10 周四 | Mixture of experts | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%204%20-%20MoEs.pdf) | MoE 结构与路由、负载均衡损失、DeepSeek v3 均衡策略、稳定性与微调问题、upcycling、DeepSeek MoE v1–v3 |  |
| 5 | 4/15 周二 | GPUs | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%205%20-%20GPUs.pdf) | GPU 执行模型与内存层级；低精度、算子融合、重计算、访存合并、tiling；推导 FlashAttention 前向 | A1 截止<br>**A2 发布**：[代码](https://github.com/stanford-cs336/assignment2-systems/tree/spring2025) · [说明 PDF](https://github.com/stanford-cs336/assignment2-systems/blob/spring2025/cs336_spring2025_assignment2_systems.pdf) · [排行榜](https://github.com/stanford-cs336/assignment2-systems-leaderboard/tree/main) |
| 6 | 4/17 周四 | Kernels, Triton | Tatsu | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_06.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_06.py) | benchmark 与 profiling、kernel fusion、CUDA kernel、Triton（GeLU、softmax）、torch.compile |  |
| 7 | 4/22 周二 | Parallelism | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%207%20-%20Parallelism%20basics.pdf) | 集合通信；ZeRO 1/2/3（FSDP）、流水线并行、张量并行、序列并行；3D 并行与主流模型配置 |  |
| 8 | 4/24 周四 | Parallelism | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_08.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_08.py) | 集合通信、torch.distributed、benchmark；用代码实现数据 / 张量 / 流水线并行 |  |
| 9 | 4/29 周二 | Scaling laws | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%209%20-%20Scaling%20laws%20basics.pdf) | 数据 scaling law 的历史与理论；架构、优化器、深宽、batch size、muP 的缩放；Chinchilla 三种方法 | **A3 发布**：[代码](https://github.com/stanford-cs336/assignment3-scaling/tree/spring2025) · [说明 PDF](https://github.com/stanford-cs336/assignment3-scaling/blob/spring2025/cs336_spring2025_assignment3_scaling.pdf) |
|  | 4/30 周三 | — |  |  |  | A2 截止 |
| 10 | 5/1 周四 | Inference | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_10.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_10.py) | 推理的算术强度、吞吐与延迟；KV cache 压缩、Transformer 替代架构、量化、剪枝、speculative sampling |  |
| 11 | 5/6 周二 | Scaling laws | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%2011%20-%20Scaling%20details.pdf) | muP 详解；CerebrasGPT、MiniCPM、DeepSeek、Llama 3、Hunyuan、MiniMax-01 的缩放配方 | A3 截止<br>**A4 发布**：[代码](https://github.com/stanford-cs336/assignment4-data/tree/spring2025) · [说明 PDF](https://github.com/stanford-cs336/assignment4-data/blob/spring2025/cs336_spring2025_assignment4_data.pdf) · [排行榜](https://github.com/stanford-cs336/assignment4-data-leaderboard) |
| 12 | 5/8 周四 | Evaluation | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_12.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_12.py) | perplexity；知识、指令遵循、agent、推理、安全基准；评测的真实性与有效性 |  |
| 13 | 5/13 周二 | Data | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_13.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_13.py) | 预训练数据集演进：BERT → GPT-2 WebText → Common Crawl → CCNet → C4 → GPT-3 → The Pile → Gopher → LLaMA → RefinedWeb → Dolma → DCLM 等 |  |
| 14 | 5/15 周四 | Data | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_14.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_14.py) | 过滤算法（KenLM、fastText）、语言识别 / 质量 / 毒性过滤、去重 |  |
| 15 | 5/20 周二 | Alignment - SFT/RLHF | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%2015%20-%20RLHF%20Alignment.pdf) | SFT 数据与风格、事实性、安全；midtraining；RLHF 数据与标注；PPO、DPO |  |
| 16 | 5/22 周四 | Alignment - RL | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%2016%20-%20RLVR.pdf) | DPO 收尾；PPO 实现细节；GRPO；案例：DeepSeek R1、Kimi K1.5、Qwen 3 |  |
|  | 5/23 周五 | — |  |  |  | A4 截止<br>**A5 发布**：[代码](https://github.com/stanford-cs336/assignment5-alignment/tree/spring2025) · [说明 PDF](https://github.com/stanford-cs336/assignment5-alignment/blob/spring2025/cs336_spring2025_assignment5_alignment.pdf) |
| 17 | 5/27 周二 | Alignment - RL | Percy | [交互讲义](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_17.json) · [源码](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/lecture_17.py) | LM 的 RL 设定、policy gradient、从零走一遍训练流程 |  |
| 18 | 5/29 周四 | Guest Lecture by [Junyang Lin](https://justinlin610.github.io/) |  |  |  |  |
| 19 | 6/3 周二 | Guest lecture by [Mike Lewis](https://ai.meta.com/people/209431298931133/mike-lewis/) |  |  |  |  |
|  | 6/6 周五 | — |  |  |  | A5 截止 |

---

*本页由 `scripts/build_pages.py` 根据官网源码解析结果（`data/schedule-2025.json`）生成；链接已固定到具体提交或标签，官方仓库日后更新也不会失效。*
