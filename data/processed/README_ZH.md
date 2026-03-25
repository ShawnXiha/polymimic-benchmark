# 处理后数据说明（中文）

## 当前包含的处理后数据文件

- `dataset_metadata.json` — 数据集级元信息，包括原始来源目录、记录数、family 列表以及是否检测到 GlycoShape 压缩包
- `records.jsonl` — 标准化后的完整处理数据集
- `train.jsonl` — 训练集
- `validation.jsonl` — 验证集
- `test.jsonl` — 留出测试集

## 数据集统计

- 总记录数：`883`
- 训练集：`584`
- 验证集：`182`
- 测试集：`117`

## 这些文件如何生成

处理后数据由以下命令生成：

```bash
python3 scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape
```

## 处理流程

数据准备脚本执行了以下步骤：

1. 发现 GlycoShape `*.zip` 原始归档或表格型来源
2. 从原始归档中提取结构字段
3. 对 glycan 表达进行标准化
4. 对标准化结构进行 token 化
5. 推断结构特征，包括 family、composition、branch count 和 length
6. 形成统一的记录表
7. 构建 family-aware 的训练/验证/测试划分

## 相关实现文件

- `scripts/prepare_dataset.py`
- `src/polymimic/data/glycoshape.py`
- `src/polymimic/data/constraints.py`
- `src/polymimic/data/glycowork_loader.py`
- `src/polymimic/data/paths.py`
