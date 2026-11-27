# 标普 500 成分股结构化数据集 · S&P 500 Constituents Dataset

[English](README.en.md) · [Español](README.es.md) · [Português](README.pt.md)

把标普 500 成分股名单整理成机器可直接读取的结构化数据：CSV 与 JSONL 两种格式，每周自动从维基百科同步更新。

> **不是投资建议。** 指数成分只是事实记录——某家公司是否在指数里，不构成任何买入、卖出或持有建议。本数据集只做事实整理，不含评级、不含预测。

## 数据概览

- **503 行 = 500 家公司**（其中 Alphabet、Fox、News Corp 三家各有两类股票，每类各占一行，故多出 3 行）
- **11 个 GICS 行业**全覆盖
- 字段：代码、公司名、GICS 行业、GICS 子行业、总部所在地、CIK 编号、纳入指数日期
- 来源：维基百科「List of S&P 500 companies」成分表，逐字段原样抄录，源里没有的值留空、绝不推测补写（详见 [SOURCE.md](SOURCE.md)）

## 文件

| 文件 | 说明 |
| --- | --- |
| `data/sp500.csv` | CSV 格式，一行一只股票 |
| `data/sp500.jsonl` | JSON Lines 格式，一行一个 JSON 对象 |
| `scripts/refresh.py` | 刷新脚本（纯 Python 标准库）：重新抓取并生成两份数据，打印新增/删除/变更条数 |

也可以直接从 [Releases](https://github.com/Ezra-Zhao/sp500-constituents-dataset/releases) 下载数据文件。

## 字段说明（Schema）

| 字段 | 含义 | 示例 |
| --- | --- | --- |
| `symbol` | 股票代码（维基百科写法，类别股用点号，如 `BRK.B`；部分行情源写作 `BRK-B`） | `AAPL` |
| `company` | 公司名称 | `Apple Inc.` |
| `gics_sector` | GICS 行业（共 11 个） | `Information Technology` |
| `gics_sub_industry` | GICS 子行业 | `Technology Hardware, Storage & Peripherals` |
| `headquarters` | 总部所在地 | `Cupertino, California` |
| `cik` | 美国证监会 CIK 编号（10 位，含前导零） | `0000320193` |
| `date_added` | 纳入标普 500 的日期（YYYY-MM-DD） | `1982-11-30` |

## 快速使用

```python
import pandas as pd

df = pd.read_csv("data/sp500.csv")          # CSV
df = pd.read_json("data/sp500.jsonl", lines=True)  # JSONL

tech = df[df["gics_sector"] == "Information Technology"]
print(len(df), "rows /", df["gics_sector"].nunique(), "sectors")
```

```bash
# 不装任何库，直接用命令行看某个行业有几家
python3 -c "import json; rows=[json.loads(l) for l in open('data/sp500.jsonl')]; print(sum(r['gics_sector']=='Energy' for r in rows))"
```

## 更新机制

- GitHub Actions 每周一自动运行 `scripts/refresh.py`，有成分变动时自动提交新数据。
- 本地手动刷新：`python3 scripts/refresh.py`（无需安装任何第三方包）。
- 每次刷新都会打印差异摘要（added / removed / changed 各多少条）。

## 许可证

- **数据**（`data/` 下文件）：[CC BY 4.0](LICENSE-DATA)——可自由使用、改编和商用，注明出处即可（请同时标注维基百科为来源、以及本仓库）。
- **代码**（`scripts/` 等）：[MIT](LICENSE)，© 2026 Guangyi Zhao。

本项目与 S&P Dow Jones Indices、维基百科均无隶属或背书关系；「S&P 500」为 S&P Dow Jones Indices LLC 的商标，此处仅用于如实说明数据所记录的指数成分。
