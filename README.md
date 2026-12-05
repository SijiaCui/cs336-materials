# CS336 · Language Modeling from Scratch 资料整理

Stanford CS336（从零构建语言模型）公开材料的中文索引：2024–2026 三届的课表、讲义、作业和录像。所有链接都固定到具体提交，官方仓库在下一届被覆盖后也不会失效；官方仓库以 git 子模块收录，可以一条命令拉到本地离线看。

> 官方主页：<https://cs336.stanford.edu/>　·　讲师：[Tatsunori Hashimoto](https://thashim.github.io/)、[Percy Liang](https://cs.stanford.edu/~pliang/)  
> 本仓库是非官方的学习整理，课程材料版权归 Stanford CS336 课程团队所有。

## 快速入口

| | 2026（最新） | 2025 | 2024 |
|---|---|---|---|
| 课表 · 讲义 · 每讲要点 | [spring2026](spring2026/README.md) | [spring2025](spring2025/README.md) | [spring2024](spring2024/README.md) |
| 课程录像 | [YouTube](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV) | [YouTube](https://www.youtube.com/playlist?list=PLoROMvodv4rOY23Y0BoGoBGgQ1zmU_MT_) | 无公开录像 |
| 官方讲义仓库 | [lectures](https://github.com/stanford-cs336/lectures/tree/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e) | [spring2025-lectures](https://github.com/stanford-cs336/spring2025-lectures/tree/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b) | [spring2024-lectures](https://github.com/stanford-cs336/spring2024-lectures/tree/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba) |
| 官网 | [cs336.stanford.edu](https://cs336.stanford.edu/) | [存档](https://cs336.stanford.edu/spring2025/) | [存档](https://cs336.stanford.edu/spring2024/) |

- **[作业汇总](assignments/README.md)**：五个作业的内容要点，以及三届的说明 PDF、代码、排行榜对照
- **[自学资源与课程信息](resources.md)**：前置要求、自学用 GPU 价格、课程政策（AI 工具、合作、迟交）

## 课程简介

这门课借鉴「从零写一个操作系统」的课程思路，带学生走完开发语言模型的全过程：预训练数据的收集与清洗、Transformer 的构建、模型训练，以及部署前的评测。课程 5 学分，以动手实现为主，作业脚手架很少，代码量远大于一般 AI 课程。

两位讲师的讲义风格不同：Percy 的讲义是**可执行的 Python 程序**（2025 起可在浏览器里逐步查看执行轨迹，即课表里的「交互讲义」），Tatsu 的讲义是 **PDF 幻灯片**。

| 作业 | 主题 | 一句话 |
|---|---|---|
| A1 | Basics | 从零实现 BPE 分词器、Transformer、AdamW，训练一个小 LM |
| A2 | Systems | profiling、用 Triton 写 FlashAttention-2、DDP / FSDP 分布式训练 |
| A3 | Scaling | 通过训练 API 做实验、拟合 scaling law，找计算最优配置 |
| A4 | Data | 把 Common Crawl 过滤、去重成预训练数据 |
| A5 | Alignment & Reasoning RL | SFT / GRPO 等后训练方法，提升数学推理 |

## 按主题导航（三届对照）

同一主题在不同年份的讲次，点击直接打开讲义（交互讲义或 PDF）：

<!-- topics:start -->
| 主题 | 2026 | 2025 | 2024 |
|---|---|---|---|
| 课程概览与分词 | [L1](https://cs336.stanford.edu/lectures/?trace=lecture_01) | [L1](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_01.json) | [L1](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_01.py) |
| PyTorch 与资源核算（FLOPs、显存） | [L2](https://cs336.stanford.edu/lectures/?trace=lecture_02) | [L2](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_02.json) | [L2](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_02.py) |
| 架构与超参 | [L3](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_03.pdf) | [L3](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%203%20-%20architecture.pdf) | [L3](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%203%20-%20architecture.pdf) |
| 注意力替代架构 / MoE | [L4](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_04.pdf) | [L4](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%204%20-%20MoEs.pdf) | [L4](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%204%20-%20details%20%2B%20MoEs.pdf) |
| GPU / TPU | [L5](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_05.pdf) | [L5](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%205%20-%20GPUs.pdf) | [L5](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%205%20-%20GPUs.pdf) |
| Kernel 与 Triton | [L6](https://cs336.stanford.edu/lectures/?trace=lecture_06) | [L6](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_06.json) | [L6](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_06.py) |
| 并行训练 | [L7](https://cs336.stanford.edu/lectures/?trace=lecture_07) · [L8](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_08.pdf) | [L7](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%207%20-%20Parallelism%20basics.pdf) · [L8](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_08.json) | [L7](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%207%20-%20Parallelism%20basics.pdf) · [L8](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_08.py) |
| Scaling laws | [L9](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_09.pdf) · [L11](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_11.pdf) | [L9](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%209%20-%20Scaling%20laws%20basics.pdf) · [L11](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%2011%20-%20Scaling%20details.pdf) | [L9](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%209%20-%20Scaling%20laws%20basics.pdf) · [L10](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2010%20-%20Scaling%20details.pdf) |
| 推理（inference） | [L10](https://cs336.stanford.edu/lectures/?trace=lecture_10) | [L10](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_10.json) | — |
| 评测 | [L12](https://cs336.stanford.edu/lectures/?trace=lecture_12) | [L12](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_12.json) | [L17](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2017%20-%20Evals.pdf) |
| 数据 | [L13](https://cs336.stanford.edu/lectures/?trace=lecture_13) · [L14](https://cs336.stanford.edu/lectures/?trace=lecture_14) | [L13](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_13.json) · [L14](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_14.json) | [L11](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_11.py) · [L12](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_12.py) · [L13](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_13.py) · [L14](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/lecture_14.py) |
| SFT / RLHF | [L15](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_15.pdf) | [L15](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%2015%20-%20RLHF%20Alignment.pdf) | [L15](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2015%20-%20Alignment%20by%20SFT.pdf) · [L16](https://github.com/stanford-cs336/spring2024-lectures/blob/2eab561d4fc5f0bd77ab68afc85dd563a0b107ba/nonexecutable/Lecture%2016%20-%20Alignment%20by%20RLHF.pdf) |
| 推理能力的 RL（RLVR、GRPO） | [L16](https://github.com/stanford-cs336/lectures/blob/de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e/lecture_16.pdf) | [L16](https://github.com/stanford-cs336/spring2025-lectures/blob/b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b/nonexecutable/2025%20Lecture%2016%20-%20RLVR.pdf) · [L17](https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/lecture_17.json) | — |
| 多模态 | [L17](https://cs336.stanford.edu/lectures/?trace=lecture_17) | — | — |
| 客座讲座 | Daniel Selsam、Dan Fu | [Junyang Lin](https://justinlin610.github.io/)、[Mike Lewis](https://ai.meta.com/people/209431298931133/mike-lewis/) | [Ce Zhang](https://zhangce.github.io/)、[Aakanksha Chowdhery](https://www.achowdhery.com) |
<!-- topics:end -->

## 学习建议

- **以 2026 为主线**：内容最新、录像齐全；想换个讲法或补背景时对照 2025。2024 的 Percy 讲义可以在 VS Code 里打断点单步执行。
- **跟着课表节奏做作业**：每个作业在对应讲次发布（见各年课表的「作业」列），先听完相关讲次再动手。
- **先 CPU 后 GPU**：官方建议先在 CPU 上把实现调对，再用 GPU 跑训练（A1、A4、A5）或做 benchmark（A2）。算力选择见 [resources.md](resources.md)。

## 离线获取官方材料

官方仓库以子模块收录在 `official/` 下，默认不下载，按需拉取（浅克隆）：

```sh
git clone https://github.com/SijiaCui/cs336-materials.git
cd cs336-materials

./scripts/fetch.sh 2026              # 2026 讲义 + 作业（检出约 290 MB）
./scripts/fetch.sh 2025 lectures     # 只要 2025 讲义（约 155 MB）
./scripts/fetch.sh 2024 assignments  # 只要 2024 作业（约 90 MB）
./scripts/fetch.sh website           # 官网源码（含 2024、2025 存档页）
./scripts/fetch.sh all               # 全部 19 个子模块（检出约 700 MB）
```

## 仓库结构

```
.
├── README.md                 总览（本页）
├── spring2026/README.md      2026 课表：讲义链接 + 每讲要点 + 作业节点
├── spring2025/README.md      2025 课表
├── spring2024/README.md      2024 课表
├── assignments/README.md     作业汇总与三届对照
├── resources.md              前置要求、自学 GPU、课程政策
├── official/                 官方仓库（git 子模块，固定到具体提交）
│   ├── website/              官网源码 stanford-cs336.github.io
│   ├── lectures/spring20XX/  各届讲义仓库
│   └── assignments/spring20XX/assignmentN-*/  各届作业仓库（2025 版取自标签 spring2025）
├── data/schedule-20XX.json   从官网源码解析出的结构化课表
└── scripts/
    ├── fetch.sh              按年份 / 类别拉取子模块
    ├── parse_schedule.py     解析官网 HTML 课表 → JSON
    └── build_pages.py        JSON → 各年课表页与本页的主题表
```

## 与官网的差异（勘误）

整理时发现官网上有几处链接已经失效，本仓库都改成了可用的永久链接：

- **2025 作业说明 PDF**：存档页指向各作业仓库的 `main` 分支，但 `main` 已更新为 2026 版、旧 PDF 被删除。2025 版实际保存在标签 `spring2025`，本仓库改链到这个标签。
- **2025 A5**：链接用的是不存在的 `master` 分支，同样改链到 `spring2025`。
- **2026 A5 可选 Part 2**：指向 `main` 上的 2025 版文件名，该文件已不存在，改为 2026 版 `cs336_spring2026_assignment5_supplement_safety_rlhf.pdf`。

另外，2026 讲义仓库 `lectures` 和作业仓库很可能在下一届被沿用并覆盖，所以本仓库的 GitHub 链接都钉在 2026 学期结束后的提交上。「交互讲义」托管在官网上，无法固定版本；如果日后失效，可以在本地用对应讲义仓库自行编译查看（方法见各讲义仓库的 README）。

## 维护

官网更新后重新生成页面：

```sh
git submodule update --init --remote official/website
python3 scripts/parse_schedule.py official/website/index.html > data/schedule-2026.json
python3 scripts/build_pages.py
```

新学期上线时，在 `scripts/build_pages.py` 中加入新年份的配置、固定提交和每讲要点，并在 `.gitmodules` 中加入对应子模块。

## 版权说明

讲义、幻灯片、作业和录像的版权均属于 Stanford CS336 课程团队。本仓库只做索引与导航，通过子模块引用官方仓库，没有复制其中的内容。官方仓库中 `spring2025-lectures` 采用 MIT 许可证，其余仓库未声明许可证；使用前请遵守各仓库的条款，选课学生请遵守 Stanford 荣誉准则。
