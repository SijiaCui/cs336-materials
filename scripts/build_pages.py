#!/usr/bin/env python3
"""Generate spring20XX/README.md from data/schedule-20XX.json.

    python3 scripts/build_pages.py

Every GitHub link is rewritten to a pinned commit or tag, because the official
repos (lectures, assignment1-basics, ...) are reused across years and files get
renamed or removed. The pins match the submodules under official/.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GH = "https://github.com/stanford-cs336"

# Pinned refs; keep in sync with .gitmodules / the submodule commits.
PIN = {
    "lectures": "de53a9f979a6ee35f7d13a5e1aadee5ea1afc58e",             # Spring 2026
    "spring2025-lectures": "b98b08a98d9d47a69bbdcb4e96a58aa48ee4d13b",
    "spring2024-lectures": "2eab561d4fc5f0bd77ab68afc85dd563a0b107ba",
}
A2026 = {
    "assignment1-basics": "a158843b20107949f1a8d7df1b05cd33b9166712",
    "assignment2-systems": "ca8bc81a59b70516f7ebb2da4808daade877c736",
    "assignment3-scaling": "03e9372992e913061b9e78b5cfcb62ad8a87de35",
    "assignment4-data": "0555bea66369872d912652debf10b115ca0688c8",
    "assignment5-alignment": "c2734a26308710949fe13226960a1e8cece94b7e",
}
A2024 = {
    "spring2024-assignment1-basics": "dae79d035bf866a71d81a02b0c023980d537b16d",
    "spring2024-assignment2-systems": "6849ecb981c83e8a979b1ccca9a0e26949adcb9a",
    "spring2024-assignment3-scaling": "3f16a055d73e8626f1491c0548d7fb339703df15",
    "spring2024-assignment4-data": "a5cd5b75d2b6a17b96b6e1c3c7eb267bec8e1291",
    "spring2024-assignment5-alignment": "fcbfe2b3b72cb9e5536b93ba12265d04b8ca4cca",
}

WEEKDAY = {"Mon": "一", "Tue": "二", "Tues": "二", "Wed": "三", "Thu": "四",
           "Thurs": "四", "Fri": "五", "Sat": "六", "Sun": "日"}
MONTH = {"March": 3, "April": 4, "May": 5, "June": 6}

YEARS = {
    2026: {
        "title": "Spring 2026",
        "site": "https://cs336.stanford.edu/",
        "lecture_repo": "lectures",
        "trace_base": "https://cs336.stanford.edu/lectures/?trace=",
        "video": "https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV",
        "staff": "讲师 Tatsunori Hashimoto、Percy Liang；助教 Herman Brunborg、Marcel Rød、Steven Cao",
        "when": "2026-03-30 – 06-03，周一/周三 15:00–16:20，Skilling Auditorium",
    },
    2025: {
        "title": "Spring 2025",
        "site": "https://cs336.stanford.edu/spring2025/",
        "lecture_repo": "spring2025-lectures",
        "trace_base": "https://cs336.stanford.edu/spring2025-lectures/?trace=var/traces/",
        "video": "https://www.youtube.com/playlist?list=PLoROMvodv4rOY23Y0BoGoBGgQ1zmU_MT_",
        "staff": "讲师 Tatsunori Hashimoto、Percy Liang；助教 Neil Band、Marcel Rød、Rohith Kuditipudi",
        "when": "2025-04-01 – 06-06，周二/周四 15:00–16:20，NVIDIA Auditorium",
    },
    2024: {
        "title": "Spring 2024",
        "site": "https://cs336.stanford.edu/spring2024/",
        "lecture_repo": "spring2024-lectures",
        "trace_base": None,
        "video": None,
        "staff": "讲师 Tatsunori Hashimoto、Percy Liang；助教 Nelson Liu、Gabriel Poesia",
        "when": "2024-04-01 – 06-05，周一/周三 13:30–14:50，McMurtry Building Oshman Presentation Space",
    },
}

# 每讲要点：根据讲义源码的章节函数与 PDF 幻灯片标题整理。
NOTES = {
    2026: {
        "1": "课程动机与 LM 现状、课程大纲；分词：字符 / 字节 / 词级分词器，BPE 训练",
        "2": "张量与内存、GPU 上的张量、einops（einsum / reduce / rearrange）、矩阵乘 FLOPs、算术强度、反向传播 FLOPs、优化器与训练循环",
        "3": "Pre/Post-Norm、RMSNorm、门控激活（*GLU）、并行层、RoPE；FFN 倍数 / 头数 / 宽深比 / 词表等超参共识；z-loss、QK-Norm、logit soft-capping；GQA/MQA、滑动窗口与交错注意力",
        "4": "线性注意力、Mamba-2、Gated DeltaNet、混合架构、DeepSeek 稀疏注意力（DSA）；MoE 路由（Top-K）、负载均衡损失与 DeepSeek v3 无辅助损失均衡、稳定性、upcycling、DeepSeek MoE v1–v3",
        "5": "GPU 执行模型与内存层级、TPU；低精度（MXFP8）、算子融合、重计算、访存合并、tiling、wave quantization；推导 FlashAttention 前向",
        "6": "GPU 回顾、benchmark 与 profiling、GeLU 朴素 / 内置 / 编译版对比；Triton 入门：GeLU、softmax、行求和、matmul+ReLU kernel",
        "7": "集合通信、硬件互联、torch.distributed；用代码实现数据并行、张量并行、流水线并行",
        "8": "集合通信原语、TPU vs GPU 互联；ZeRO 1/2/3（FSDP）、流水线并行与 zero-bubble、张量并行、序列并行、专家并行；3D/4D 并行及 DeepSeek、Llama 3、Qwen 3 等模型的并行配置",
        "9": "数据 scaling law 的历史与理论；架构、优化器、深宽、临界 batch size、muP 的缩放规律；Chinchilla 三种拟合方法（IsoFLOPs 等）",
        "10": "推理的算术强度、吞吐与延迟；KV cache 压缩、量化、剪枝；speculative sampling",
        "11": "公开缩放配方：MiniCPM（muP、WSD 学习率）、DeepSeek、Qwen、Kimi K2、Llama 3、MiniMax-01；StepFun 的 LR/batch 网格研究、Muon；muP 推导及其鲁棒性",
        "12": "perplexity；考试类、对话类、agent、纯推理、安全基准；评测的真实性与有效性",
        "13": "原始数据源（Common Crawl、Wikipedia、GitHub、arXiv）与版权；从 BERT、GPT-2 WebText、CCNet、C4、GPT-3、The Pile、Gopher 到近期预训练数据集",
        "14": "文本转换、过滤、去重、数据配比、后训练数据",
        "15": "SFT 数据（FLAN、Alpaca、OpenAssistant 等）及风格、事实性、安全；midtraining；RLHF 数据与标注；PPO、DPO 推导与变体；过优化与 mode collapse",
        "16": "PPO 实现细节（GAE、reward shaping）；GRPO 及其长度偏差；案例：DeepSeek R1、Kimi K1.5、Qwen 3（含 agentic RL）",
        "17": "CLIP、SigLIP、LLaVA / LLaVA-OneVision、Qwen-VL / Qwen2-VL / Qwen3-VL、Chameleon",
    },
    2025: {
        "1": "课程动机、LM 现状、课程组成；分词：字符 / 字节 / 词级分词器，BPE",
        "2": "张量与内存、einops 与 jaxtyping、矩阵乘 FLOPs、梯度 FLOPs、模型参数、优化器与训练循环",
        "3": "Pre/Post-Norm、RMSNorm、*GLU、并行层、RoPE；超参共识；z-loss、QK-Norm；GQA/MQA、滑动窗口注意力",
        "4": "MoE 结构与路由、负载均衡损失、DeepSeek v3 均衡策略、稳定性与微调问题、upcycling、DeepSeek MoE v1–v3",
        "5": "GPU 执行模型与内存层级；低精度、算子融合、重计算、访存合并、tiling；推导 FlashAttention 前向",
        "6": "benchmark 与 profiling、kernel fusion、CUDA kernel、Triton（GeLU、softmax）、torch.compile",
        "7": "集合通信；ZeRO 1/2/3（FSDP）、流水线并行、张量并行、序列并行；3D 并行与主流模型配置",
        "8": "集合通信、torch.distributed、benchmark；用代码实现数据 / 张量 / 流水线并行",
        "9": "数据 scaling law 的历史与理论；架构、优化器、深宽、batch size、muP 的缩放；Chinchilla 三种方法",
        "10": "推理的算术强度、吞吐与延迟；KV cache 压缩、Transformer 替代架构、量化、剪枝、speculative sampling",
        "11": "muP 详解；CerebrasGPT、MiniCPM、DeepSeek、Llama 3、Hunyuan、MiniMax-01 的缩放配方",
        "12": "perplexity；知识、指令遵循、agent、推理、安全基准；评测的真实性与有效性",
        "13": "预训练数据集演进：BERT → GPT-2 WebText → Common Crawl → CCNet → C4 → GPT-3 → The Pile → Gopher → LLaMA → RefinedWeb → Dolma → DCLM 等",
        "14": "过滤算法（KenLM、fastText）、语言识别 / 质量 / 毒性过滤、去重",
        "15": "SFT 数据与风格、事实性、安全；midtraining；RLHF 数据与标注；PPO、DPO",
        "16": "DPO 收尾；PPO 实现细节；GRPO；案例：DeepSeek R1、Kimi K1.5、Qwen 3",
        "17": "LM 的 RL 设定、policy gradient、从零走一遍训练流程",
    },
    2024: {
        "1": "课程概况、动机、简史、课程组成（分词见同仓库 tokenization.py）",
        "2": "张量、FLOPs、梯度、模块与参数、数据加载、优化器、训练循环、checkpoint、混合精度",
        "3": "Pre/Post-Norm、RMSNorm、*GLU、并行层、RoPE；超参共识；分词器（SentencePiece、BPE / Unigram）；GQA/MQA、滑动窗口注意力",
        "4": "分词器与注意力细节收尾；MoE 结构、路由、负载均衡、稳定性、upcycling",
        "5": "GPU 执行模型与内存层级；低精度、算子融合、重计算、访存合并、tiling；推导 FlashAttention 前向",
        "6": "benchmark 与 profiling、kernel fusion、CUDA kernel、Triton、PTX、torch.compile、softmax / matmul kernel",
        "7": "集合通信；ZeRO 1/2/3（FSDP）、流水线并行、张量并行、序列并行；3D 并行",
        "8": "硬件、集合通信、torch.distributed、CUDA streams、DDP、张量并行、流水线并行",
        "9": "数据 scaling law 的历史与理论；架构、优化器、深宽、batch size、muP 的缩放；Chinchilla 三种方法",
        "10": "muP、CerebrasGPT、MiniCPM（WSD）、DeepSeek 的缩放配方",
        "11": "预训练数据源：BERT、Books、Wikipedia、Common Crawl、CCNet、The Pile、Gutenberg、StackExchange、GitHub、Gopher、LLaMA、RefinedWeb、Dolma",
        "12": "过滤：KenLM、fastText、DSIR；语言识别、质量、毒性过滤",
        "13": "去重：哈希、Bloom filter、后缀数组、MinHash、LSH；版权",
        "14": "训练阶段与数据：指令 / 对话、长上下文、infilling、领域数据、推理、自蒸馏",
        "15": "SFT 数据、安全微调、LoRA / QLoRA",
        "16": "RLHF 数据与标注、PPO、DPO",
        "17": "perplexity、MMLU 等基准、Chatbot Arena、AlpacaEval、安全评测、数据污染检测",
    },
}

LINK_LABEL = {"code": "代码", "preview": "说明 PDF", "leaderboard": "排行榜",
              "optional part 2": "可选 Part 2"}


def fmt_date(s: str) -> str:
    m = re.match(r"(\w+)\s+(\w+)\s+(\d+)", s)
    if not m:
        return s
    wd, mon, day = m.groups()
    return f"{MONTH.get(mon, mon)}/{day} 周{WEEKDAY.get(wd, wd)}"


def split_topic(t: str):
    m = re.match(r"(.*?)\s*[\[(](Percy|Tatsu)[\])]\s*$", t)
    if m:
        return m.group(1), m.group(2)
    return t, ""


def pin_lecture_url(year: int, url: str) -> str:
    repo = YEARS[year]["lecture_repo"]
    m = re.match(rf"{GH}/{repo}/blob/[^/]+/(.+)$", url)
    if m:
        return f"{GH}/{repo}/blob/{PIN[repo]}/{m.group(1)}"
    return url


def lecture_cells(year: int, row: dict) -> str:
    repo = YEARS[year]["lecture_repo"]
    parts = []
    for m in row["materials"]:
        url = m["url"]
        trace = re.search(r"trace=(?:var/traces/)?(lecture_\d+)(_recording)?", url)
        if trace:
            name, rec = trace.groups()
            if rec:
                parts.append(f"[录课版]({url})")
                continue
            src = f"{GH}/{repo}/blob/{PIN[repo]}/{name}.py"
            parts.append(f"[交互讲义]({url}) · [源码]({src})")
        elif url.endswith(".py"):
            parts.append(f"[源码]({pin_lecture_url(year, url)})")
        elif url.lower().endswith(".pdf"):
            parts.append(f"[幻灯片 PDF]({pin_lecture_url(year, url)})")
        else:
            parts.append(f"[{m['text']}]({url})")
    return " · ".join(parts)


def pin_assignment_url(year: int, url: str) -> str:
    m = re.match(rf"{GH}/([\w-]+)(?:/(tree|blob)/([^/]+)(?:/(.+))?)?/?$", url)
    if not m:
        return url
    repo, kind, _ref, path = m.groups()
    if "leaderboard" in repo:
        return url
    if year == 2026 and repo in A2026:
        ref = A2026[repo]
        if path == "cs336_spring2025_assignment5_supplement_safety_rlhf.pdf":
            # 官网链接指向的旧文件已不在 main 上；2026 版补充材料：
            path = "cs336_spring2026_assignment5_supplement_safety_rlhf.pdf"
    elif year == 2025 and repo in A2026:
        ref = "spring2025"  # 2025 版保存在 tag spring2025（main 已更新为 2026 版）
    elif year == 2024 and repo in A2024:
        ref = A2024[repo]
    else:
        return url
    if path:
        return f"{GH}/{repo}/blob/{ref}/{path}"
    return f"{GH}/{repo}/tree/{ref}"


def deadline_cell(year: int, row: dict) -> str:
    events = re.findall(r"Assignment (\d) (out|due)", row["deadlines"])
    if not events:
        return ""
    links = [f"[{LINK_LABEL.get(l['text'].lower(), l['text'])}]({pin_assignment_url(year, l['url'])})"
             for l in row["deadline_links"]]
    out = []
    for num, kind in events:
        if kind == "due":
            out.append(f"A{num} 截止")
        else:
            out.append(f"**A{num} 发布**" + (("：" + " · ".join(links)) if links else ""))
    return "<br>".join(out)


def build(year: int) -> str:
    cfg = YEARS[year]
    rows = json.loads((ROOT / f"data/schedule-{year}.json").read_text(encoding="utf-8"))
    lines = [
        f"# CS336 {cfg['title']}",
        "",
        f"> 官方页面：<{cfg['site']}>　·　{cfg['staff']}  ",
        f"> 时间地点：{cfg['when']}",
        "",
        "[← 返回总览](../README.md)　·　[作业详情](../assignments/README.md)",
        "",
    ]
    res = [f"- 讲义仓库：[stanford-cs336/{cfg['lecture_repo']}]({GH}/{cfg['lecture_repo']}/tree/{PIN[cfg['lecture_repo']]})"
           f"（本仓库子模块 `official/lectures/spring{year}`，拉取：`./scripts/fetch.sh {year} lectures`）"]
    if cfg["video"]:
        res.append(f"- 课程录像：[YouTube 播放列表]({cfg['video']})（Stanford Online）")
    else:
        res.append("- 课程录像：该届官网未提供公开录像")
    if cfg["trace_base"]:
        res.append("- 「交互讲义」是 Percy 的可执行讲义（Python 代码逐步执行的轨迹），在浏览器里打开；"
                   "「幻灯片 PDF」是 Tatsu 的讲义")
    else:
        res.append("- 本届 Percy 的讲义是可执行的 Python 文件，官方建议在 VS Code 里断点单步阅读；"
                   "Tatsu 的讲义为 PDF")
    lines += ["## 资源", ""] + res + ["", "## 课表", "",
              "| # | 日期 | 主题 | 讲师 | 讲义 | 要点 | 作业 |",
              "|---|---|---|---|---|---|---|"]
    for r in rows:
        topic, who = split_topic(r["topic"])
        guests = r["topic_links"]
        if guests and topic.lower().startswith("guest"):
            name = guests[0]["text"]
            topic = topic.replace(name, f"[{name}]({guests[0]['url']})")
        num = r["num"] if r["num"] not in ("-", "—") else ""
        note = NOTES[year].get(num, "") if num else ""
        cells = [num, fmt_date(r["date"]), topic or "—", who,
                 lecture_cells(year, r), note, deadline_cell(year, r)]
        lines.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    lines += ["", "---", "",
              f"*本页由 `scripts/build_pages.py` 根据官网源码解析结果（`data/schedule-{year}.json`）生成；"
              "链接已固定到具体提交或标签，官方仓库日后更新也不会失效。*", ""]
    return "\n".join(lines)


# 按主题把三届的讲次对齐；值为讲次编号（字符串）列表。
TOPICS = [
    ("课程概览与分词", {2026: ["1"], 2025: ["1"], 2024: ["1"]}),
    ("PyTorch 与资源核算（FLOPs、显存）", {2026: ["2"], 2025: ["2"], 2024: ["2"]}),
    ("架构与超参", {2026: ["3"], 2025: ["3"], 2024: ["3"]}),
    ("注意力替代架构 / MoE", {2026: ["4"], 2025: ["4"], 2024: ["4"]}),
    ("GPU / TPU", {2026: ["5"], 2025: ["5"], 2024: ["5"]}),
    ("Kernel 与 Triton", {2026: ["6"], 2025: ["6"], 2024: ["6"]}),
    ("并行训练", {2026: ["7", "8"], 2025: ["7", "8"], 2024: ["7", "8"]}),
    ("Scaling laws", {2026: ["9", "11"], 2025: ["9", "11"], 2024: ["9", "10"]}),
    ("推理（inference）", {2026: ["10"], 2025: ["10"], 2024: []}),
    ("评测", {2026: ["12"], 2025: ["12"], 2024: ["17"]}),
    ("数据", {2026: ["13", "14"], 2025: ["13", "14"], 2024: ["11", "12", "13", "14"]}),
    ("SFT / RLHF", {2026: ["15"], 2025: ["15"], 2024: ["15", "16"]}),
    ("推理能力的 RL（RLVR、GRPO）", {2026: ["16"], 2025: ["16", "17"], 2024: []}),
    ("多模态", {2026: ["17"], 2025: [], 2024: []}),
]


def primary_link(year: int, row: dict) -> str:
    """The main material link of a lecture: interactive trace if any, else PDF / source."""
    for m in row["materials"]:
        if "_recording" not in m["url"]:
            url = m["url"]
            return url if "trace=" in url else pin_lecture_url(year, url)
    return ""


def topics_table() -> str:
    rows = {y: {r["num"]: r for r in json.loads((ROOT / f"data/schedule-{y}.json").read_text(encoding="utf-8"))}
            for y in YEARS}
    lines = ["| 主题 | 2026 | 2025 | 2024 |", "|---|---|---|---|"]
    for name, by_year in TOPICS:
        cells = [name]
        for y in YEARS:
            links = [f"[L{n}]({primary_link(y, rows[y][n])})" for n in by_year[y]]
            cells.append(" · ".join(links) if links else "—")
        lines.append("| " + " | ".join(cells) + " |")
    guests = []
    for y in YEARS:
        names = []
        for r in rows[y].values():
            if r["topic"].lower().startswith("guest"):
                if r["topic_links"]:
                    names.append(f"[{r['topic_links'][0]['text']}]({r['topic_links'][0]['url']})")
                else:
                    names.append(re.sub(r"(?i)^guest lecture(?: by|:)\s*", "", r["topic"]))
        guests.append("、".join(names))
    lines.append("| 客座讲座 | " + " | ".join(guests) + " |")
    return "\n".join(lines)


def update_readme_topics():
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- topics:start -->", "<!-- topics:end -->"
    if start not in text:
        return
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    readme.write_text(f"{head}{start}\n{topics_table()}\n{end}{tail}", encoding="utf-8")
    print("updated README.md topics table")


def main():
    for year in YEARS:
        out = ROOT / f"spring{year}" / "README.md"
        out.parent.mkdir(exist_ok=True)
        out.write_text(build(year), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    update_readme_topics()


if __name__ == "__main__":
    main()
