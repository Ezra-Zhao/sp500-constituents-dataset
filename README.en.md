# S&P 500 Constituents Dataset

[中文](README.md) · [Español](README.es.md) · [Português](README.pt.md)

The S&P 500 constituents list as clean, machine-readable structured data — CSV and JSONL, refreshed automatically from Wikipedia every week.

> **Not investment advice.** Index membership is a fact, not a recommendation. Being in (or out of) the index says nothing about whether a stock should be bought, sold, or held. This dataset contains facts only — no ratings, no forecasts.

## At a glance

- **503 rows** (500 companies; Alphabet, Fox Corporation, and News Corp each have two share classes, listed as separate rows)
- All **11 GICS sectors**
- Fields: symbol, company, GICS sector, GICS sub-industry, headquarters, CIK, date added
- Source: the constituents table of Wikipedia's "List of S&P 500 companies", copied field-by-field. Where the source has no value, the field ships empty — nothing is inferred or fabricated (see [SOURCE.md](SOURCE.md)).

## Files

| File | Description |
| --- | --- |
| `data/sp500.csv` | CSV, one row per listed security |
| `data/sp500.jsonl` | JSON Lines, one JSON object per row |
| `scripts/refresh.py` | Refresh script (Python standard library only): re-fetches, regenerates both files, prints an added/removed/changed summary |

Data files are also attached to every [Release](https://github.com/Ezra-Zhao/sp500-constituents-dataset/releases).

## Schema

| Field | Meaning | Example |
| --- | --- | --- |
| `symbol` | Ticker symbol in Wikipedia format (class shares use a dot, e.g. `BRK.B`; some data vendors write `BRK-B`) | `AAPL` |
| `company` | Company name | `Apple Inc.` |
| `gics_sector` | GICS sector (11 in total) | `Information Technology` |
| `gics_sub_industry` | GICS sub-industry | `Technology Hardware, Storage & Peripherals` |
| `headquarters` | Headquarters location | `Cupertino, California` |
| `cik` | SEC CIK number (10 digits, zero-padded) | `0000320193` |
| `date_added` | Date added to the S&P 500 (YYYY-MM-DD) | `1982-11-30` |

## Quick start

```python
import pandas as pd

df = pd.read_csv("data/sp500.csv")                 # CSV
df = pd.read_json("data/sp500.jsonl", lines=True)  # JSONL

tech = df[df["gics_sector"] == "Information Technology"]
print(len(df), "rows /", df["gics_sector"].nunique(), "sectors")
```

```bash
# Count one sector with nothing but the standard library
python3 -c "import json; rows=[json.loads(l) for l in open('data/sp500.jsonl')]; print(sum(r['gics_sector']=='Energy' for r in rows))"
```

## Updates

- A GitHub Actions workflow runs `scripts/refresh.py` every Monday and commits any changes.
- Run it locally any time: `python3 scripts/refresh.py` (no third-party packages needed).
- Every run prints a diff summary (how many rows were added / removed / changed).

## License

- **Data** (`data/`): [CC BY 4.0](LICENSE-DATA) — free to use, adapt, and use commercially with attribution (please credit both Wikipedia as the source and this repository).
- **Code** (`scripts/`, etc.): [MIT](LICENSE), © 2026 Guangyi Zhao.

This project is not affiliated with or endorsed by S&P Dow Jones Indices or Wikipedia. "S&P 500" is a trademark of S&P Dow Jones Indices LLC, used here only to factually describe the index membership recorded in the data.
