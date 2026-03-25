# Reset Roadmap: AI 多糖拟态论文与 Repo 重规划

## 🎯 One-line reset

本项目从今天起不再以“主动学习 + 极化 MD 发现多糖-受体隐蔽结合位点”作为主线，而改为：

> **构建一个可复现的、约束感知的 AI 多糖拟态生成与评估框架，用于生成并筛选在结构语法上接近天然多糖的候选分子/候选结构。**

这个 framing 更适合当前仓库状态，也更容易形成一篇高质量、边界清晰、证据闭环的论文。

---

## 🧭 为什么要重置

当前仓库的真实状态是：

- 规划文档很多，真实代码很少
- `experiments/stage1_baseline/` 有对接 smoke test，但不足以支撑一篇完整的 MD/主动学习论文
- 旧主线的实验依赖重、验证链长、攻击面大，容易过度承诺
- 外部 glycan ML 生态已经形成：**benchmark / representation / pretraining / generation** 是更自然的切入点

因此，新路线必须满足三个条件：

1. **能尽快开始写代码**
2. **能尽快开始写论文主干**
3. **论文结论完全由 repo 里的可复现实验支撑**

---

## 🧪 新的最小可发表核心（Minimal Publishable Core）

### 核心论文问题

如何在显式结构约束下，生成并评估“多糖启发（polysaccharide-inspired）”候选结构，使其同时满足：

- 合法的糖链/聚合物结构语法
- 可控的组成与分支特征
- 与天然多糖库相比具有合理的新颖性与多样性
- 至少一个下游效用指标（如 motif 保留、简单属性 surrogate、或 docking-ready 筛选分数）

### 核心论文贡献

1. **表示层**：统一的多糖/多糖拟态表示（graph + canonical string）
2. **方法层**：一个约束感知生成方法（先从可实现版本做起）
3. **评估层**：一套面向多糖拟态的 validity / novelty / diversity / utility 评估协议
4. **资源层**：一个可复现 repo，能从数据处理走到主表格和主图

### 明确不主张的内容

- 不主张“发现了新的真实生物活性多糖”
- 不主张“已经完成实验生物学验证”
- 不主张“完整还原了多糖真实溶液动力学”

这些都只能放在未来工作或下游扩展里。

---

## 🧱 新主线与旧材料的关系

### 保留并复用

| 文件 | 用法 |
|---|---|
| `天然多糖计算机模拟研究思路.md` | 作为领域背景和问题空间综述 |
| `literature.md` | 作为相关工作种子库 |
| `项目计划.md` | 复用其中的“GNN + 活性预测 + 生成”思路，而不是整篇照搬 |
| `skills/paper-planning/*` | 继续作为论文规划规则 |
| `skills/experiment-pipeline/*` | 继续作为实验执行框架 |

### 降级为参考，不再作为当前主线

| 文件 | 原因 |
|---|---|
| `paper-plan.md` | 主线聚焦于 cryptic glycan-receptor binding，过重且与当前代码不匹配 |
| `experiment-plan.md` | 依赖 MD / docking / AF3 / enhanced sampling 的完整链条，当前不可直接支撑 |
| `research-proposal.md` | 可保留为未来“下游 case study”方向 |
| `experiments/stage1_baseline/*` | 作为可选下游验证资产，不作为主论文内核 |

---

## 🧠 新论文 framing

### 推荐论文题目方向

1. **Constraint-Aware Generation and Evaluation of Polysaccharide-Inspired Candidates**
2. **Toward Reproducible AI Polysaccharide Mimicry: Representation, Generation, and Evaluation**
3. **A Reproducible Benchmark and Constraint-Aware Generator for Polysaccharide-Inspired Structures**

### 推荐摘要骨架

1. 多糖结构复杂、表示困难、设计空间稀疏
2. 现有 glycan ML 多聚焦表征/预测，缺少面向“拟态生成”的统一任务设置
3. 我们提出一个约束感知框架：表示 + 生成 + 评估
4. 在公开 glycan/polysaccharide 数据与自建约束任务上验证
5. 结果表明该框架在合法性、约束满足率和结构多样性上优于基线

### 最窄可 defend claim

> 在多糖启发候选生成任务中，显式结构约束和层次化表示能够显著提升生成候选的有效率与目标家族可控性，同时保持可接受的新颖性和多样性。

这是比“生成的东西真有生物学作用”更稳、更适合当前阶段的 claim。

---

## 🏗️ Repo 该长成什么样

```mermaid
flowchart TD
    accTitle: Reset Repo Architecture
    accDescr: The repository is reorganized around a reproducible data to model to evaluation to paper pipeline for polysaccharide-inspired generation.

    data_raw["data/raw\nsource glycan or polysaccharide records"]
    data_proc["data/processed\ncanonicalized graphs and strings"]
    src_data["src/polymimic/data\nparsers and canonicalization"]
    src_repr["src/polymimic/representation\nencoders and featurizers"]
    src_models["src/polymimic/models\nbaselines and generator"]
    src_eval["src/polymimic/eval\nvalidity novelty diversity utility"]
    scripts["scripts/\ntrain eval generate figures"]
    results["results/\ncheckpoints tables figures"]
    paper["paper/\nmanuscript figures tables"]

    data_raw --> src_data --> data_proc
    data_proc --> src_repr --> src_models
    src_models --> src_eval
    src_eval --> results
    scripts --> src_data
    scripts --> src_models
    scripts --> src_eval
    results --> paper
```

### 目标目录结构

| 路径 | 作用 |
|---|---|
| `src/polymimic/data/` | 多糖表示、解析、canonicalization、dataset split |
| `src/polymimic/representation/` | graph/string/token 表示与特征抽取 |
| `src/polymimic/models/` | baseline predictor、generator、constraint module |
| `src/polymimic/eval/` | validity、novelty、diversity、constraint satisfaction、utility |
| `scripts/` | 统一 CLI：prepare / train / generate / evaluate / make-figures |
| `configs/` | YAML 实验配置 |
| `data/` | 原始与处理后数据 |
| `results/` | 可复现结果产物 |
| `paper/` | 论文源码与图表 |

---

## 🛠️ 代码开发主计划

### Phase 0 — Scope freeze（现在）

目标：冻结贡献边界，不再来回切主线。

交付物：

- 本文件 `reset-roadmap.md`
- 更新后的 `README.md`
- 一句话 claim + 主表格设计 + 主图设计

### Phase 1 — Data and representation

目标：先把“多糖是什么、如何编码”做成稳定软件层。

必须完成：

1. 选定输入格式：IUPAC / GlycoCT / WURCS 中至少一种作为主格式
2. 构建内部 canonical representation
3. 输出 graph 与 string 两套表示
4. 产出可复现 dataset split

最先要写的代码：

- `src/polymimic/data/schema.py`
- `src/polymimic/data/parsers.py`
- `src/polymimic/data/canonicalize.py`
- `scripts/prepare_dataset.py`

### Phase 2 — Baseline models

目标：先有能跑的 baseline，再谈新方法。

建议 baseline：

- rule-based / descriptor baseline
- graph encoder baseline（MPNN / GIN / RGCN 级别）
- string baseline（token model 或小型 transformer）

最先要写的代码：

- `src/polymimic/models/baseline_graph.py`
- `src/polymimic/models/baseline_string.py`
- `scripts/train_baseline.py`
- `scripts/evaluate_baseline.py`

### Phase 3 — Constraint-aware generation

目标：做一个**可解释、可复现、可消融**的生成器，而不是过早追求最大模型。

推荐先做的最小方法：

- 以 graph/string latent model 为基础
- 加入显式约束头：
  - 单体组成约束
  - 分支度约束
  - motif 保留约束
  - 长度/复杂度约束

最先要写的代码：

- `src/polymimic/models/generator.py`
- `src/polymimic/models/constraints.py`
- `scripts/train_generator.py`
- `scripts/sample_candidates.py`

### Phase 4 — Evaluation and figures

目标：论文只写 repo 能自动再生的结果。

主评估维度：

| 维度 | 含义 |
|---|---|
| Validity | 结构是否合法、是否满足语法约束 |
| Constraint Satisfaction | 是否满足指定组成/分支/motif 目标 |
| Novelty | 是否区别于训练库 |
| Diversity | 候选之间是否足够多样 |
| Utility | 至少一个任务效用指标 |

可选 utility：

- surrogate property predictor
- motif retrieval score
- docking-ready filter score（只作为下游 case study）

最先要写的代码：

- `src/polymimic/eval/metrics.py`
- `src/polymimic/eval/benchmark.py`
- `scripts/run_benchmark.py`
- `scripts/make_figures.py`

### Phase 5 — Paper package

目标：论文和 repo 同步收敛。

必须形成：

- 主结果表
- 消融表
- 数据流程图
- 方法总览图
- failure case 图

---

## 📄 论文写作主计划

### 论文结构

| 章节 | 现在该写什么 |
|---|---|
| Abstract | 先写 problem + method + evaluation setting，不写夸张效果 |
| Introduction | 写清 glycan ML 已有工作与“拟态生成”缺口 |
| Method | 只围绕 representation、constraints、generator 三部分 |
| Experiments | 先写 benchmark protocol，再写模型结果 |
| Related Work | 分为 glycan ML、polymer generation、molecular constrained generation |
| Conclusion | 提前写 limitation：仅为 computational candidates |

### Figure plan

| 图号 | 内容 |
|---|---|
| Fig.1 | 任务定义图：天然多糖库 → 约束输入 → 候选生成 → 评估 |
| Fig.2 | 方法总览图：representation + generator + constraints |
| Fig.3 | 主结果图：validity / constraint satisfaction / novelty / diversity |
| Fig.4 | case study：若干生成候选与 motif 对齐 |
| Fig.5 | failure cases 与 limitation analysis |

### 表格 plan

| 表格 | 内容 |
|---|---|
| Table 1 | 数据集与任务定义 |
| Table 2 | 主比较结果 |
| Table 3 | 消融实验 |
| Table 4 | 约束类型与成功率 |

---

## 🔬 实验执行顺序（严格）

```mermaid
flowchart LR
    accTitle: Experiment Execution Order
    accDescr: The reset project executes from data and baselines to constrained generation and then paper artifacts.

    s0["Phase 0\nfreeze scope"] --> s1["Phase 1\ndata pipeline"]
    s1 --> s2["Phase 2\nbaseline predictors"]
    s2 --> s3["Phase 3\nconstraint-aware generator"]
    s3 --> s4["Phase 4\nevaluation and ablation"]
    s4 --> s5["Phase 5\npaper tables and figures"]
```

禁止跳步：

- 没有 dataset pipeline，不写 generator
- 没有 baseline，不写“新方法超越基线”
- 没有自动评估脚本，不写结果表
- 没有复现实验命令，不封 paper 结论

---

## ⚠️ 风险与规避

| 风险 | 规避策略 |
|---|---|
| 数据源格式混乱 | 先只支持一种主格式，其他格式作为 future work |
| 生成结果看起来像训练集复读 | 强制做 novelty / nearest-neighbor / overlap 分析 |
| utility 指标太弱 | 把论文定位为 method/resource paper，而不是 biological discovery paper |
| 代码量失控 | 先做最小 baseline + 最小 generator，不追求大模型 |
| 写作与代码脱节 | 所有图表必须由脚本自动生成 |

---

## 🚀 接下来立即执行的 12 步

### 今天

1. 冻结主线：采用本 roadmap 的 framing
2. 确定主输入格式与数据源优先级
3. 建立 `src/`, `scripts/`, `configs/`, `data/`, `results/`, `paper/` 目录
4. 写 `prepare_dataset.py` 和最小 schema

### 接下来 2–3 天

5. 完成 canonicalization 与 dataset split
6. 实现 graph baseline 和 string baseline 二选一先跑通
7. 明确主评估指标与基线表头
8. 起草 Introduction 和 Method 的骨架

### 接下来 1 周

9. 实现 constraint-aware generator 的第一版
10. 跑第一轮主比较与消融
11. 画 Fig.1 / Fig.2 / Table 1 / Table 2
12. 写出论文摘要初稿与实验部分框架

---

## ✅ 这一轮重规划的最终输出

这一轮不追求“直接写完论文”，而是确保项目从今天开始具备三个条件：

1. **有统一主线**：从 docking-heavy 方向切换到 generative benchmark 方向
2. **有真实 repo 目标结构**：后续代码知道该写到哪里
3. **有紧接着可执行的下一步动作**：可以立刻开始写数据与 baseline 代码

如果后续要继续推进，下一轮最自然的动作不是再做抽象 brainstorming，而是：

> **直接开始搭建 `src/polymimic/data/*` 与 `scripts/prepare_dataset.py`，把项目从“计划仓库”变成“代码仓库”。**

---

## 📚 本次重规划使用到的高价值线索

- 本地旧文档显示：当前 repo 以规划为主，代码资产极少
- Oracle 建议：收缩为 method/resource paper，先做 minimal publishable core
- 外部参考显示：glycan ML 已经有 benchmark、representation、foundation model，但“polysaccharide-inspired generation + evaluation”仍有空间

因此，这个 reset 的核心不是“推翻一切”，而是：

> **保留背景、保留文献、保留写作模板，放弃过重主张，把所有努力收束到一个可复现的生成与评估主线。**
