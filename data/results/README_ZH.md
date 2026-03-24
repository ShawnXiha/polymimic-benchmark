# 分析结果说明（中文）

## 用途

本目录提供面向出版方的实验结果摘要，用于支持多糖启发生成 benchmark 的数据提交需求。

这些结果摘要是**所有论文图表数据的标准来源**。此处提供的 JSON 文件（如 `stage_summary.json`）包含了论文正文及补充材料中报告的精确指标数值。

## 仓库中的标准结果位置

完整的机器生成结果文件仍保存在仓库以下目录：

- `results/stage1_baseline/`
- `results/stage2_tuning/`
- `results/stage3_method/`
- `results/stage4_ablation/`

本资料包则提供压缩后的摘要和结果索引，便于出版提交。

## 当前包含文件

- `stage_summary.json` — 各实验阶段主要发现的紧凑摘要
- `file_index.json` — 标准结果文件及用途索引

## 汇总后的主要发现

- 阶段 1 建立了可运行的 benchmark / resource 基线。
- 阶段 2 提升了 reranking 的稳定性，但未解决 target-family control 问题。
- 阶段 3 的 `family_representation` 相比调优后的基线显著提升了 constraint satisfaction 和 target-family control。
- 阶段 4 表明移除 family conditioning 会显著破坏主要收益；分支敏感评估进一步证明 branch 信息确实有效。
