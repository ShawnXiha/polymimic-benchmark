from __future__ import annotations

from pathlib import Path
from textwrap import dedent

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt


OUT_DIR = Path(__file__).resolve().parent
PPTX_PATH = OUT_DIR / "polymimic_public_talk_zh.pptx"
SCRIPT_PATH = OUT_DIR / "polymimic_public_talk_script_zh.md"

WIDE_W = Inches(13.333)
WIDE_H = Inches(7.5)

COLORS = {
    "cream": RGBColor(248, 241, 222),
    "paper": RGBColor(255, 250, 239),
    "forest": RGBColor(58, 107, 53),
    "sage": RGBColor(203, 209, 143),
    "mustard": RGBColor(227, 180, 72),
    "terracotta": RGBColor(224, 122, 95),
    "charcoal": RGBColor(44, 44, 44),
    "muted": RGBColor(101, 101, 92),
    "white": RGBColor(255, 255, 255),
    "gray": RGBColor(215, 215, 205),
}

FONT = "Microsoft YaHei"


slides = [
    {
        "title": "让计算机更可控地生成“像多糖”的候选结构",
        "tag": "Polymimic Benchmark",
        "kind": "title",
        "bullets": [
            "一个面向普通听众的研究汇报版本",
            "关键词：多糖结构、可控生成、可复现实验、诚实边界",
        ],
        "script": "大家好，今天我用一个尽量不依赖专业背景的方式，介绍这个项目。我们不是在宣称发现了新的药物，也不是做了湿实验验证；我们做的是一个计算机方法和 benchmark：让程序更可控地生成“结构上像某类多糖”的候选结构。",
    },
    {
        "title": "先用一个比喻：多糖像“会分叉的糖链积木”",
        "kind": "analogy",
        "bullets": [
            "小分子像一块零件，多糖更像一串积木",
            "积木种类重要：用了哪些糖单元",
            "连接方式也重要：直链、分叉、重复模式",
        ],
        "script": "如果说一个小分子像一块零件，那么多糖更像一串会分叉的积木。它不只是有哪些积木，还包括这些积木怎么排、哪里分叉、有没有重复模式。这个结构复杂性，就是后面计算机生成会遇到的核心困难。",
    },
    {
        "title": "难点不是“写出一个字符串”，而是同时满足多个结构要求",
        "kind": "problem",
        "bullets": [
            "组成要对：糖单元比例不能乱",
            "拓扑要对：分支数量和形状要像",
            "家族要对：看起来属于目标类别",
            "还要避免直接复制已有样本",
        ],
        "script": "在计算机里，结构最后常常会变成字符串或图。但问题不是随便写出一个合法字符串，而是同时满足很多条件：组成对、分支对、家族对，还不能只是把训练集里的结构原样拿回来。",
    },
    {
        "title": "常见思路容易顾此失彼",
        "kind": "compare",
        "left": "一次性生成",
        "right": "检索再筛选",
        "bullets": [
            "一次性生成：容易组成和分支互相打架",
            "检索再筛选：稳定，但新颖性和家族控制有限",
            "我们的目标：让控制信号更可解释、更可审计",
        ],
        "script": "一个朴素做法是一次性把整个结构生成出来，但组成和分支常常互相影响。另一个做法是从已有库里找相似结构再筛选，比较稳定，但容易缺少新颖性，也不一定真的能控制目标家族。我们的目标不是追求黑箱，而是让每个控制信号更清楚。",
    },
    {
        "title": "核心直觉：先决定“用哪些积木”，再决定“怎么分叉”",
        "kind": "pipeline",
        "steps": ["输入目标线索", "组成条件分配", "拓扑/分支组装", "统一评价"],
        "script": "这就是这篇工作的核心直觉：把问题拆开。第一步先根据目标家族和组成线索，决定候选结构应该用哪些糖单元；第二步再根据分支线索，把这些单元组装成带分叉的结构。这样每一步错在哪里，都更容易检查。",
    },
    {
        "title": "这个项目真正交付的是：benchmark + 透明方法 + 可复现结果",
        "kind": "three",
        "cards": [
            ("Benchmark", "统一数据、任务和指标"),
            ("Heuristic Method", "透明的层级生成流程"),
            ("Artifacts", "脚本和 JSON/JSONL 结果可追踪"),
        ],
        "script": "这项工作的价值不只在一个方法名字上。更重要的是：我们把任务、数据、指标和结果文件组织成一个可复现的 benchmark。别人可以看到每个数字来自哪个脚本和哪个 artifact。",
    },
    {
        "title": "数据规模不大，但适合做可审计 benchmark",
        "kind": "data",
        "bullets": [
            "总记录：883 条 GlycoShape-derived records",
            "训练/验证/测试：584 / 182 / 117",
            "家族是长尾分布：很多家族样本很少",
            "因此我们特别报告 low-support family stress test",
        ],
        "script": "数据不是一个超大规模训练集，而是一个适合做审计的 benchmark。总共 883 条记录，并且按家族切分。它还有一个现实问题：家族分布很长尾，很多类别样本非常少，所以我们单独做了低样本家族的压力测试。",
    },
    {
        "title": "我们怎么判断“生成得好不好”？",
        "kind": "metrics",
        "bullets": [
            "基础合法性：非空、括号平衡",
            "约束满足：组成线索是否接近",
            "家族控制：是否落到目标家族",
            "新颖性/多样性：不是简单复制",
            "边界指标：mass utility 仍然较弱",
        ],
        "script": "评价指标也尽量拆开。我们不只看一个总分，而是分别看基础合法性、约束满足、家族控制、新颖性、多样性，以及一个目前仍然较弱的 mass utility。这样可以避免一个漂亮数字掩盖具体失败模式。",
    },
    {
        "title": "主要结果：可控性明显提升，但 utility 仍是短板",
        "kind": "result",
        "numbers": [
            ("目标家族控制", "0.0000 → 0.6978"),
            ("约束满足", "0.6056 → 0.8690"),
            ("新颖性", "0.0000 → 1.0000"),
            ("Mass utility", "0.0946 → 0.0114"),
        ],
        "script": "最核心的结果是：相比调好的检索重排序 baseline，我们的方法把目标家族控制从 0 提高到约 0.70，约束满足也明显提高，同时保持新颖性。但我们也诚实保留一个短板：mass utility 没有变好，反而更低。",
    },
    {
        "title": "为什么要做 ablation？为了知道到底哪个部件在起作用",
        "kind": "ablation",
        "bullets": [
            "去掉 family：家族控制几乎消失",
            "去掉 branch：普通指标可能看不出来",
            "加入 branch/topology 指标后，差异变清楚",
            "这说明：benchmark 设计本身也是贡献",
        ],
        "script": "Ablation 的作用是拆开验证。去掉 family conditioning 后，家族控制基本消失。去掉 branch conditioning 时，普通组成指标一开始看不出变化；加入 branch accuracy 和 topology-depth accuracy 后，差异就出现了。这说明 benchmark 设计不是配角，而是核心贡献的一部分。",
    },
    {
        "title": "我们还做了 masked-field 诊断，减少“自说自话”的风险",
        "kind": "masked",
        "bullets": [
            "遮住 components：约束满足 0.8690 → 0.4957",
            "遮住 branch：branch accuracy 1.0000 → 0.7059",
            "遮住 family：target family 0.6978 → 0.0000",
            "目的：让每个输入线索的作用可见",
        ],
        "script": "一个 reviewer 可能会问：你是不是把评价字段直接喂给生成器，所以指标当然好？为降低这个风险，我们做 masked-field 诊断：遮住某个字段，再用原始 query 评价。结果显示，每个字段确实对应影响特定指标，这让依赖关系更透明。",
    },
    {
        "title": "边界很重要：这不是药物发现结论，也不是湿实验验证",
        "kind": "boundary",
        "bullets": [
            "不声称生物活性",
            "不声称真实物理稳定性",
            "不声称已经完成药物/材料发现",
            "当前最可靠结论：结构控制更好、结果可复现",
        ],
        "script": "这里必须强调边界。我们没有证明这些候选结构有生物活性，也没有做湿实验或完整物理模拟。当前最可靠的结论是：在这个 benchmark 上，结构控制更好，失败模式更透明，结果更容易复现。",
    },
    {
        "title": "一句话总结",
        "kind": "summary",
        "bullets": [
            "把多糖候选生成拆成“组成”和“拓扑”两步",
            "显著提升家族控制和约束满足",
            "用 ablation 和 masked-field 诊断解释结果",
            "诚实保留 mass utility 和实验验证边界",
        ],
        "script": "最后一句话总结：这个项目把多糖候选生成拆成组成和拓扑两步，在可控性上取得了明显提升；同时用 ablation 和 masked-field 诊断解释哪些信号在起作用；但我们也明确承认 mass utility 和真实实验验证仍然是未来工作。",
    },
    {
        "title": "Q&A 可能会被问到的问题",
        "kind": "qa",
        "bullets": [
            "Q1：这是不是生成真实可用药物？不是，当前只支持结构/统计 mimicry。",
            "Q2：为什么不用更复杂的深度模型？数据规模和可审计性优先。",
            "Q3：下一步最重要是什么？更独立的 utility 指标和真实验证。",
        ],
        "script": "如果现场提问，最可能问三类问题：第一，这是不是药物发现？答案是否定的。第二，为什么不用大模型？因为当前数据规模和可审计性更适合透明方法。第三，下一步是什么？最重要的是更独立的 utility 指标和真实验证。",
    },
]


def add_textbox(slide, x, y, w, h, text, size=24, color="charcoal", bold=False, align=None):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    p = tf.paragraphs[0]
    p.text = text
    if align:
        p.alignment = align
    run = p.runs[0]
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = COLORS[color]
    return box


def add_title(slide, title, idx):
    add_textbox(slide, Inches(0.65), Inches(0.28), Inches(11.2), Inches(0.55), title, 25, "charcoal", True)
    add_textbox(slide, Inches(12.25), Inches(0.35), Inches(0.45), Inches(0.25), f"{idx:02d}", 10, "muted", False, PP_ALIGN.RIGHT)
    line = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(0.65), Inches(0.95), Inches(1.25), Inches(0.05))
    line.fill.solid()
    line.fill.fore_color.rgb = COLORS["mustard"]
    line.line.fill.background()


def add_footer(slide):
    add_textbox(slide, Inches(0.65), Inches(7.08), Inches(5.8), Inches(0.2), "Polymimic Benchmark | 面向普通听众的中文介绍", 8, "muted")


def bullet_list(slide, bullets, x=0.85, y=1.35, w=5.7, h=4.8, size=19):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, item in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.space_after = Pt(10)
        run = p.runs[0]
        run.font.name = FONT
        run.font.size = Pt(size)
        run.font.color.rgb = COLORS["charcoal"]
    return box


def add_panel(slide, x, y, w, h, fill="paper", line="gray"):
    shape = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = COLORS[fill]
    shape.line.color.rgb = COLORS[line]
    shape.line.width = Pt(1)
    return shape


def connector(slide, x1, y1, x2, y2, color="forest"):
    line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    line.line.color.rgb = COLORS[color]
    line.line.width = Pt(2)
    return line


def create_slide(prs, item, idx):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = COLORS["cream"]
    add_footer(slide)

    if item["kind"] == "title":
        block = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(0), Inches(0), Inches(4.2), WIDE_H)
        block.fill.solid()
        block.fill.fore_color.rgb = COLORS["forest"]
        block.line.fill.background()
        add_textbox(slide, Inches(0.6), Inches(0.65), Inches(3.1), Inches(0.35), item["tag"], 13, "sage", True)
        add_textbox(slide, Inches(4.65), Inches(1.15), Inches(7.7), Inches(1.7), item["title"], 34, "charcoal", True)
        bullet_list(slide, item["bullets"], x=4.75, y=3.35, w=6.7, h=1.6, size=20)
        for i, label in enumerate(["结构控制", "可复现", "边界清楚"]):
            add_panel(slide, 4.75 + i * 2.15, 5.4, 1.8, 0.7, "paper")
            add_textbox(slide, Inches(4.9 + i * 2.15), Inches(5.58), Inches(1.5), Inches(0.25), label, 14, "forest", True, PP_ALIGN.CENTER)
        return slide

    add_title(slide, item["title"], idx)

    if item["kind"] == "analogy":
        bullet_list(slide, item["bullets"], x=0.85, y=1.35, w=5.2, h=4.8)
        x0 = 7.0
        y0 = 1.65
        labels = ["Gal", "Glc", "Man", "Fuc", "Neu"]
        positions = [(0, 0), (1.25, 0), (2.5, 0), (1.25, 1.15), (2.5, -1.0)]
        for a, b in [(0, 1), (1, 2), (1, 3), (2, 4)]:
            connector(slide, x0 + positions[a][0] + 0.35, y0 + positions[a][1] + 0.35, x0 + positions[b][0] + 0.35, y0 + positions[b][1] + 0.35)
        for label, (dx, dy) in zip(labels, positions):
            circ = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.OVAL, Inches(x0 + dx), Inches(y0 + dy), Inches(0.75), Inches(0.75))
            circ.fill.solid()
            circ.fill.fore_color.rgb = COLORS["mustard"]
            circ.line.color.rgb = COLORS["forest"]
            add_textbox(slide, Inches(x0 + dx + 0.08), Inches(y0 + dy + 0.22), Inches(0.58), Inches(0.2), label, 10, "charcoal", True, PP_ALIGN.CENTER)
        add_textbox(slide, Inches(7.05), Inches(5.25), Inches(4.5), Inches(0.5), "同样的“积木”，不同的连接方式，含义可能完全不同", 16, "forest", True)

    elif item["kind"] == "problem":
        for i, bullet in enumerate(item["bullets"]):
            add_panel(slide, 0.9 + (i % 2) * 5.8, 1.35 + (i // 2) * 2.0, 4.9, 1.25, "paper")
            add_textbox(slide, Inches(1.15 + (i % 2) * 5.8), Inches(1.65 + (i // 2) * 2.0), Inches(4.35), Inches(0.45), bullet, 18, "charcoal", True)

    elif item["kind"] == "compare":
        add_panel(slide, 0.9, 1.35, 5.3, 3.6, "paper")
        add_panel(slide, 7.05, 1.35, 5.3, 3.6, "paper")
        add_textbox(slide, Inches(1.2), Inches(1.65), Inches(4.7), Inches(0.4), item["left"], 24, "terracotta", True, PP_ALIGN.CENTER)
        add_textbox(slide, Inches(7.35), Inches(1.65), Inches(4.7), Inches(0.4), item["right"], 24, "forest", True, PP_ALIGN.CENTER)
        add_textbox(slide, Inches(1.25), Inches(2.55), Inches(4.5), Inches(1.2), "像一口气搭完整座桥：快，但容易不稳。", 18, "charcoal")
        add_textbox(slide, Inches(7.45), Inches(2.55), Inches(4.5), Inches(1.2), "像从旧桥里找一座相似的：稳，但可能不新。", 18, "charcoal")
        add_textbox(slide, Inches(2.6), Inches(5.45), Inches(8.0), Inches(0.55), "我们要的是：可控、可解释、可审计", 24, "forest", True, PP_ALIGN.CENTER)

    elif item["kind"] == "pipeline":
        xs = [0.9, 3.9, 6.9, 9.9]
        for i, step in enumerate(item["steps"]):
            add_panel(slide, xs[i], 2.35, 2.25, 1.25, "paper")
            add_textbox(slide, Inches(xs[i] + 0.15), Inches(2.75), Inches(1.95), Inches(0.35), step, 17, "forest", True, PP_ALIGN.CENTER)
            if i < 3:
                connector(slide, xs[i] + 2.25, 2.98, xs[i + 1], 2.98, "terracotta")
        add_textbox(slide, Inches(1.05), Inches(4.6), Inches(10.9), Inches(0.7), "拆成两步后，错误不再混在一起：组成错、分支错、家族错都能单独检查。", 20, "charcoal", True, PP_ALIGN.CENTER)

    elif item["kind"] == "three":
        for i, (head, body) in enumerate(item["cards"]):
            add_panel(slide, 0.95 + i * 4.05, 1.7, 3.35, 3.5, "paper")
            add_textbox(slide, Inches(1.2 + i * 4.05), Inches(2.0), Inches(2.85), Inches(0.45), head, 21, "forest", True, PP_ALIGN.CENTER)
            add_textbox(slide, Inches(1.25 + i * 4.05), Inches(3.1), Inches(2.75), Inches(0.9), body, 18, "charcoal", False, PP_ALIGN.CENTER)

    elif item["kind"] in {"data", "metrics", "ablation", "masked", "boundary", "summary", "qa"}:
        bullet_list(slide, item["bullets"], x=0.95, y=1.28, w=6.2, h=5.4, size=18)
        add_panel(slide, 7.75, 1.45, 4.6, 4.6, "paper")
        motif = {
            "data": "883\nrecords",
            "metrics": "6+\nmetrics",
            "ablation": "拆开\n看作用",
            "masked": "遮住\n再测试",
            "boundary": "不夸大\n边界清楚",
            "summary": "3 个\n关键词",
            "qa": "Q&A",
        }[item["kind"]]
        add_textbox(slide, Inches(8.25), Inches(2.35), Inches(3.55), Inches(1.4), motif, 34, "forest", True, PP_ALIGN.CENTER)
        add_textbox(slide, Inches(8.25), Inches(4.25), Inches(3.55), Inches(0.7), "可控性 / 可复现 / 诚实边界", 16, "muted", False, PP_ALIGN.CENTER)

    elif item["kind"] == "result":
        for i, (label, value) in enumerate(item["numbers"]):
            y = 1.35 + i * 1.15
            add_textbox(slide, Inches(0.9), Inches(y + 0.12), Inches(3.5), Inches(0.35), label, 17, "charcoal", True)
            add_panel(slide, 4.45, y, 7.4, 0.68, "paper")
            add_textbox(slide, Inches(4.75), Inches(y + 0.12), Inches(6.7), Inches(0.35), value, 20, "forest" if i < 3 else "terracotta", True, PP_ALIGN.CENTER)
        add_textbox(slide, Inches(1.0), Inches(6.1), Inches(10.8), Inches(0.45), "好消息：结构控制明显更好；坏消息：mass utility 仍然是短板。", 19, "charcoal", True, PP_ALIGN.CENTER)

    return slide


def build_deck() -> None:
    prs = Presentation()
    prs.slide_width = WIDE_W
    prs.slide_height = WIDE_H
    prs.core_properties.title = "Polymimic Benchmark 中文浅显介绍"
    prs.core_properties.subject = "Public-friendly academic talk"
    prs.core_properties.author = "Polymimic Benchmark"

    for idx, item in enumerate(slides, start=1):
        create_slide(prs, item, idx)

    prs.save(PPTX_PATH)


def build_script() -> None:
    lines = [
        "# Polymimic Benchmark 中文讲稿",
        "",
        "定位：面向跨学科/普通听众的浅显版本，约 12-15 分钟。",
        "",
        "讲法原则：少讲公式，多讲直觉；少讲模型细节，多讲为什么要拆解、如何评价、边界在哪里。",
        "",
    ]
    for idx, item in enumerate(slides, start=1):
        lines.extend(
            [
                f"## Slide {idx}. {item['title']}",
                "",
                f"**讲稿：** {item['script']}",
                "",
                "**停顿/强调：** 这一页只强调一个点，不要把论文细节展开。",
                "",
            ]
        )

    lines.extend(
        [
            "## 建议时间分配",
            "",
            "- 开场和背景：3 分钟",
            "- 方法直觉：4 分钟",
            "- 结果和诊断：5 分钟",
            "- 边界与总结：2-3 分钟",
            "",
            "## 备用回答",
            "",
            "**问：这是不是证明了候选物有生物活性？**",
            "",
            "答：不是。当前只证明在计算 benchmark 上更好地满足结构/统计约束，不等于生物活性或实验有效。",
            "",
            "**问：为什么不用更大的深度生成模型？**",
            "",
            "答：这个数据规模和任务阶段更需要可解释、可审计的 benchmark。复杂模型可以作为下一阶段，但不能替代清楚的任务定义和评价边界。",
            "",
            "**问：最重要的下一步是什么？**",
            "",
            "答：第一是更独立的 utility 指标，第二是更真实的结构验证，第三才是更复杂的生成模型。",
            "",
        ]
    )
    SCRIPT_PATH.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_deck()
    build_script()
    print(PPTX_PATH)
    print(SCRIPT_PATH)
