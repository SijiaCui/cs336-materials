# CS336 Spring 2024

> 官方页面：<https://cs336.stanford.edu/spring2024/>　·　讲师 Tatsunori Hashimoto、Percy Liang；助教 Nelson Liu、Gabriel Poesia  
> 时间地点：2024-04-01 – 06-05，周一/周三 13:30–14:50，McMurtry Building Oshman Presentation Space

[← 返回总览](../README.md)　·　[作业详情](../assignments/README.md)

## 资源

- 讲义仓库：[stanford-cs336/spring2024-lectures](https://github.com/stanford-cs336/spring2024-lectures/tree/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba)（本仓库子模块 `official/lectures/spring2024`，拉取：`./scripts/fetch.sh 2024 lectures`）
- 课程录像：该届官网未提供公开录像
- 本届 Percy 的讲义是可执行的 Python 文件，官方建议在 VS Code 里断点单步阅读；Tatsu 的讲义为 PDF

## 课表

| # | 日期 | 主题 | 讲师 | 讲义 | 要点 | 作业 |
|---|---|---|---|---|---|---|
| 1 | 4/1 周一 | Overview, tokenization | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_01.py) | 课程概况、动机、简史、课程组成（分词见同仓库 tokenization.py） | **A1 发布**：[代码](https://github.com/stanford-cs336/spring2024-assignment1-basics/tree/dae79d035bf866a71d81a02b0c023980d537b16d) · [说明 PDF](https://github.com/stanford-cs336/spring2024-assignment1-basics/blob/dae79d035bf866a71d81a02b0c023980d537b16d/cs336_spring2024_assignment1_basics.pdf) · [排行榜](https://github.com/stanford-cs336/spring2024-assignment1-basics-leaderboard) |
| 2 | 4/3 周三 | Pytorch, resource accounting | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_02.py) | 张量、FLOPs、梯度、模块与参数、数据加载、优化器、训练循环、checkpoint、混合精度 |  |
| 3 | 4/8 周一 | Architectures, hyperparameters | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%203%20-%20architecture.pdf) | Pre/Post-Norm、RMSNorm、*GLU、并行层、RoPE；超参共识；分词器（SentencePiece、BPE / Unigram）；GQA/MQA、滑动窗口注意力 |  |
| 4 | 4/10 周三 | Mixture of experts | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%204%20-%20details%20%2B%20MoEs.pdf) | 分词器与注意力细节收尾；MoE 结构、路由、负载均衡、稳定性、upcycling |  |
| 5 | 4/15 周一 | GPUs | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%205%20-%20GPUs.pdf) | GPU 执行模型与内存层级；低精度、算子融合、重计算、访存合并、tiling；推导 FlashAttention 前向 | A1 截止 |
| 6 | 4/17 周三 | Kernels, Triton | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_06.py) | benchmark 与 profiling、kernel fusion、CUDA kernel、Triton、PTX、torch.compile、softmax / matmul kernel | **A2 发布**：[代码](https://github.com/stanford-cs336/spring2024-assignment2-systems/tree/6849ecb981c83e8a979b1ccca9a0e26949adcb9a) · [说明 PDF](https://github.com/stanford-cs336/spring2024-assignment2-systems/blob/6849ecb981c83e8a979b1ccca9a0e26949adcb9a/cs336_spring2024_assignment2_systems.pdf) |
| 7 | 4/22 周一 | Parallelism | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%207%20-%20Parallelism%20basics.pdf) | 集合通信；ZeRO 1/2/3（FSDP）、流水线并行、张量并行、序列并行；3D 并行 |  |
| 8 | 4/24 周三 | Parallelism | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_08.py) | 硬件、集合通信、torch.distributed、CUDA streams、DDP、张量并行、流水线并行 |  |
| 9 | 4/29 周一 | Scaling laws | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%209%20-%20Scaling%20laws%20basics.pdf) | 数据 scaling law 的历史与理论；架构、优化器、深宽、batch size、muP 的缩放；Chinchilla 三种方法 |  |
| 10 | 5/1 周三 | Scaling laws | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2010%20-%20Scaling%20details.pdf) | muP、CerebrasGPT、MiniCPM（WSD）、DeepSeek 的缩放配方 | A2 截止<br>**A3 发布**：[代码](https://github.com/stanford-cs336/spring2024-assignment3-scaling/tree/3f16a055d73e8626f1491c0548d7fb339703df15) · [说明 PDF](https://github.com/stanford-cs336/spring2024-assignment3-scaling/blob/3f16a055d73e8626f1491c0548d7fb339703df15/cs336_spring2024_assignment3_scaling.pdf) |
| 11 | 5/6 周一 | Data | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_11.py) | 预训练数据源：BERT、Books、Wikipedia、Common Crawl、CCNet、The Pile、Gutenberg、StackExchange、GitHub、Gopher、LLaMA、RefinedWeb、Dolma |  |
| 12 | 5/8 周三 | Data | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_12.py) | 过滤：KenLM、fastText、DSIR；语言识别、质量、毒性过滤 | A3 截止 |
|  | 5/11 周六 | — |  |  |  | **A4 发布**：[代码](https://github.com/stanford-cs336/spring2024-assignment4-data/tree/a5cd5b75d2b6a17b96b6e1c3c7eb267bec8e1291) · [说明 PDF](https://github.com/stanford-cs336/spring2024-assignment4-data/blob/a5cd5b75d2b6a17b96b6e1c3c7eb267bec8e1291/cs336_spring2024_assignment4_data.pdf) · [排行榜](https://github.com/stanford-cs336/spring2024-assignment4-data-leaderboard) |
| 13 | 5/13 周一 | Data | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_13.py) | 去重：哈希、Bloom filter、后缀数组、MinHash、LSH；版权 |  |
| 14 | 5/15 周三 | Data | Percy | [源码](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_14.py) | 训练阶段与数据：指令 / 对话、长上下文、infilling、领域数据、推理、自蒸馏 |  |
| 15 | 5/20 周一 | Alignment | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2015%20-%20Alignment%20by%20SFT.pdf) | SFT 数据、安全微调、LoRA / QLoRA |  |
| 16 | 5/22 周三 | Alignment | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2016%20-%20Alignment%20by%20RLHF.pdf) | RLHF 数据与标注、PPO、DPO |  |
|  | 5/27 周一 | Memorial Day - no classes |  |  |  | A4 截止 |
| 17 | 5/29 周三 | Evals | Tatsu | [幻灯片 PDF](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2017%20-%20Evals.pdf) | perplexity、MMLU 等基准、Chatbot Arena、AlpacaEval、安全评测、数据污染检测 | **A5 发布**：[代码](https://github.com/stanford-cs336/spring2024-assignment5-alignment/tree/fcbfe2b3b72cb9e5536b93ba12265d04b8ca4cca) · [说明 PDF](https://github.com/stanford-cs336/spring2024-assignment5-alignment/blob/fcbfe2b3b72cb9e5536b93ba12265d04b8ca4cca/cs336_spring2024_assignment5_alignment.pdf) |
| 18 | 6/3 周一 | Guest lecture by [Ce Zhang](https://zhangce.github.io/) |  |  |  |  |
| 19 | 6/5 周三 | Guest lecture by [Aakanksha Chowdhery](https://www.achowdhery.com) |  |  |  |  |

---

*本页由 `scripts/build_pages.py` 根据官网源码解析结果（`data/schedule-2024.json`）生成；链接已固定到具体提交或标签，官方仓库日后更新也不会失效。*
