# 数据处理与分析方法说明（中文）

## 范围

本目录说明如何将原始 GlycoShape 压缩包转化为标准化数据集，以及如何对生成的多糖启发候选进行分析评估。

## 数据处理方法

### 原始输入解析

- `src/polymimic/data/glycoshape.py`
  - 发现原始 `*.zip` 压缩包
  - 读取每个压缩包中的 `data.json`
  - 提取原始结构表示与元数据

### 标准化与特征提取

- `src/polymimic/data/glycowork_loader.py`
  - 加载用于 glycan 标准化的 canonicalizer
- `src/polymimic/data/constraints.py`
  - 对标准化 glycan 进行 token 化
  - 推断 composition
  - 推断 branch count
  - 推断 family 标签

### 数据集构建与划分

- `scripts/prepare_dataset.py`
  - 构建统一标准记录
  - 写出 `records.jsonl`
  - 构建 family-aware 的 `train/validation/test` 划分
  - 写出 `dataset_metadata.json`

## 分析方法

### 基线评估

- `scripts/run_benchmark.py`
- `src/polymimic/models/baselines.py`
- `src/polymimic/eval/benchmark.py`

这些文件实现了 rule-based 和 retrieval-based 等基线方法，并生成初始 benchmark 输出。

### 超参数调优

- `scripts/run_stage2_tuning.py`

该阶段对 reranking 权重进行多随机种子调优，并输出最佳配置。

### 提出方法评估

- `scripts/run_stage3_method.py`
- `src/polymimic/models/constraint_method.py`

这些文件评估 family-aware 生成方法，并将其与调优后的基线进行比较。

### 消融分析

- `scripts/run_stage4_ablation.py`

该阶段通过移除或修改特定模块，量化各组成部分的贡献。

### 指标体系

- `src/polymimic/eval/metrics.py`

当前分析涉及的指标包括：

- validity
- constraint satisfaction
- novelty
- target-family control
- mass utility
- diversity
- self-retrieval rate
- branch accuracy（用于分支敏感消融分析）

## 高层实验规划参考

- `planning/experiments/experiment-plan.md`
- `experiments/pipeline-tracker.md`
