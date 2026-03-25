# Data Package / 数据资料包

This `data/` directory is the publisher-facing data package for the repository.

该 `data/` 目录是本仓库面向出版与复现整理的数据资料包。

It contains the bilingual documentation and machine-readable artifacts needed to explain:

本目录包含用于说明以下内容的中英文文档与机器可读文件：

1. **Raw data / 原始数据**
   - Source inventory and provenance for the GlycoShape structural archives.
   - GlycoShape 结构归档的来源清单与来源追溯信息。
2. **Processed data / 处理后数据**
   - Canonical training, validation, and test splits used by the experiments.
   - 实验中实际使用的标准训练、验证与测试集划分。
3. **Processing methods / 数据处理方法**
   - How raw archives are parsed, normalized, filtered, and split.
   - 原始压缩包如何被解析、标准化、筛选并划分。
4. **Analysis methods / 分析方法**
   - Benchmarking, tuning, ablation, and metric computation protocols.
   - 基准评估、调参、消融与指标计算流程。
5. **Results / 结果**
   - Compact summaries used to populate manuscript tables and plots.
   - 用于论文图表与正文表述的紧凑结果摘要。

The subfolder READMEs provide English and Chinese details for each part:

各子目录 README 提供对应部分的中英文细节说明：

- `raw/` — raw provenance and source inventory / 原始来源与清单
- `processed/` — curated dataset files and splits / 整理后的数据与划分
- `methods/` — processing and analysis workflow / 处理与分析流程
- `results/` — canonical summaries for reporting / 用于汇报的标准结果摘要

## Structure / 目录结构

```text
data/
├── README.md
├── MANIFEST.json
├── raw/
│   ├── README_EN.md
│   ├── README_ZH.md
│   └── source_inventory.json
├── processed/
│   ├── README_EN.md
│   ├── README_ZH.md
│   ├── dataset_metadata.json
│   ├── records.jsonl
│   ├── train.jsonl
│   ├── validation.jsonl
│   └── test.jsonl
├── methods/
│   ├── README_EN.md
│   └── README_ZH.md
└── results/
    ├── README_EN.md
    ├── README_ZH.md
    ├── file_index.json
    └── stage_summary.json
```

## Data provenance / 数据来源

- The canonical raw source used to build the processed dataset is:
  `/home/qiang/datasets/GlycoShape`
- The processed dataset included in this repository was generated from those archives using:
  `scripts/prepare_dataset.py`
- The current processed dataset metadata reports:
  - total records: `883`
  - train: `584`
  - validation: `182`
  - test: `117`

- 本仓库当前处理后数据集的原始来源目录为：
  `/home/qiang/datasets/GlycoShape`
- 处理后数据由脚本 `scripts/prepare_dataset.py` 从该原始归档数据生成。
- 当前处理后数据元信息为：
  - 总记录数：`883`
  - 训练集：`584`
  - 验证集：`182`
  - 测试集：`117`

## Important packaging note / 重要说明

The raw GlycoShape archives are **not duplicated into this repository**. Instead, this package provides:

- a raw-source inventory
- bilingual provenance documentation
- regeneration instructions
- processed canonical dataset files used by the experiments

原始 GlycoShape 压缩包**未直接复制进本仓库**。当前资料包提供：

- 原始来源清单
- 中英文来源说明文档
- 可再生处理说明
- 实验实际使用的标准化处理后数据文件

This keeps the repository manageable while preserving publication-grade provenance.

这样既能保持仓库可管理，也能满足出版级资料所需的可追溯性。

## How to regenerate / 如何再生成

```bash
python3 scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape
```

This rebuilds the processed files under `data/processed/`.

该命令会重新生成 `data/processed/` 下的处理后数据文件。

## Analysis pipeline references / 分析流程参考

- Data preparation: `scripts/prepare_dataset.py`
- Raw GlycoShape archive loading: `src/polymimic/data/glycoshape.py`
- Structural feature extraction: `src/polymimic/data/constraints.py`
- Benchmarking and aggregation: `src/polymimic/eval/benchmark.py`
- Metric definitions: `src/polymimic/eval/metrics.py`
- Experiment plan: `planning/experiments/experiment-plan.md` (root-level legacy copy retained temporarily for compatibility)
- Experiment tracker: `experiments/pipeline-tracker.md`

## Results coverage / 结果覆盖范围

The `data/results/` directory contains publisher-friendly summaries of the four experimental stages:

- Stage 1 baseline benchmark
- Stage 2 hyperparameter tuning
- Stage 3 proposed method
- Stage 4 ablation analysis

`data/results/` 目录提供了四个实验阶段的出版友好型结果汇总：

- 阶段 1：基线实验
- 阶段 2：超参数调优
- 阶段 3：提出方法
- 阶段 4：消融分析

## Quick pointers / 快速索引

- Raw provenance / 原始来源：`raw/README_EN.md`, `raw/README_ZH.md`
- Processed data / 处理后数据：`processed/README_EN.md`, `processed/README_ZH.md`
- Processing and analysis / 处理与分析：`methods/README_EN.md`, `methods/README_ZH.md`
- Results summaries / 结果摘要：`results/README_EN.md`, `results/README_ZH.md`
