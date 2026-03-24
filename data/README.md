# Data Package / 数据资料包

This `data/` directory is the publisher-facing data package for the repository.

该 `data/` 目录是本仓库面向出版方整理的数据资料包。

It consolidates the required parts for a publication-grade data package:

本目录整理了出版级数据资料包所需的关键内容：

1. **Raw data provenance / 原始数据来源说明**
   - Source inventory and metadata for the GlycoShape structural archives.
   - GlycoShape 结构归档数据的来源清单与元数据。
2. **Processed dataset / 处理后数据集**
   - Canonical training, validation, and test splits used by the experiments.
   - 实验实际使用的标准训练、验证与测试集划分。
3. **Data processing methods / 数据处理方法**
   - Procedures for structural constraint extraction and sequence encoding.
   - 结构约束提取与序列编码的处理流程。
4. **Analysis methods and results / 分析方法与结果汇总**
   - Benchmark metrics, evaluation protocols, and summary findings.
   - 基准指标、评估协议及主要实验发现汇总。
5. **Plotting and table-ready data / 绘图与表格数据**
   - JSON-formatted result summaries used to generate publication figures and tables.
   - 用于生成论文插图与表格的 JSON 格式结果汇总数据。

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

这样既能保持仓库可管理，也能满足出版资料所需的可追溯性。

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
- Experiment plan: `experiment-plan.md`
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
