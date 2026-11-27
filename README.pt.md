# Conjunto de dados dos componentes do S&P 500

[中文](README.md) · [English](README.en.md) · [Español](README.es.md)

A lista de componentes do S&P 500 em formato estruturado e legível por máquinas: CSV e JSONL, atualizada automaticamente a partir da Wikipédia todas as semanas.

> **Não é recomendação de investimento.** Fazer parte do índice é um fato, não uma recomendação de compra, venda ou manutenção. Este conjunto de dados contém apenas fatos, sem classificações nem previsões.

## Resumo

- **503 linhas** (500 empresas; Alphabet, Fox e News Corp têm duas classes de ações, cada uma em sua própria linha)
- Os **11 setores GICS**
- Campos: `symbol`, `company`, `gics_sector`, `gics_sub_industry`, `headquarters`, `cik`, `date_added`
- Fonte: a tabela de componentes de “List of S&P 500 companies” na Wikipédia, copiada campo por campo; quando a fonte não tem um valor, o campo fica vazio (ver [SOURCE.md](SOURCE.md)).

## Uso rápido

```python
import pandas as pd
df = pd.read_csv("data/sp500.csv")
tech = df[df["gics_sector"] == "Information Technology"]
```

## Atualização

O GitHub Actions executa `scripts/refresh.py` toda segunda-feira e registra as alterações automaticamente. Também é possível executar localmente: `python3 scripts/refresh.py` (apenas biblioteca padrão).

## Licença

- **Dados** (`data/`): [CC BY 4.0](LICENSE-DATA), com atribuição à Wikipédia (fonte) e a este repositório.
- **Código**: [MIT](LICENSE), © 2026 Guangyi Zhao.

Sem afiliação ou endosso da S&P Dow Jones Indices ou da Wikipédia; “S&P 500” é marca da S&P Dow Jones Indices LLC, usada apenas para descrever os fatos registrados nos dados.
