# 原始数据说明（中文）

## 用途

本目录用于说明本仓库处理后多糖数据集所对应的原始数据来源。

## 原始数据主来源

- 来源目录：`/home/qiang/datasets/GlycoShape`
- 数据类型：GlycoShape 压缩归档集合（`*.zip`）
- 打包时检测到的归档数量：`883`
- 观察到的文件编号范围：`GS00001.zip` 到 `GS00934.zip`

## 为什么没有直接复制原始文件

GlycoShape 原始压缩包数量较多，且已经作为外部标准数据目录维护。为了避免在仓库中重复保存大体量归档数据，本资料包保留：

- 原始来源信息
- 压缩包清单元数据
- 精确的再生成命令
- 实验真正使用的处理后数据文件

## 原始数据如何被使用

原始 GlycoShape 压缩包由以下脚本解析：

- `src/polymimic/data/glycoshape.py`

处理后数据集由以下脚本生成：

- `scripts/prepare_dataset.py`

## 再生成命令

```bash
python3 scripts/prepare_dataset.py --source-dir /home/qiang/datasets/GlycoShape
```

## 备注

- 原始来源的清单文件见 `source_inventory.json`。
- 保存原始来源目录信息的处理后数据元文件位于 `../processed/dataset_metadata.json`。
