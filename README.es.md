# Dataset de componentes del S&P 500

[中文](README.md) · [English](README.en.md) · [Português](README.pt.md)

La lista de componentes del S&P 500 en formato estructurado y legible por máquinas: CSV y JSONL, actualizada automáticamente desde Wikipedia cada semana.

> **No es asesoramiento de inversión.** Formar parte del índice es un hecho, no una recomendación de compra, venta o mantenimiento. Este dataset contiene solo datos, sin calificaciones ni predicciones.

## Resumen

- **503 filas** (500 empresas; Alphabet, Fox y News Corp tienen dos clases de acciones, cada una en su propia fila)
- Los **11 sectores GICS**
- Campos: `symbol`, `company`, `gics_sector`, `gics_sub_industry`, `headquarters`, `cik`, `date_added`
- Fuente: la tabla de componentes de «List of S&P 500 companies» en Wikipedia, copiada campo por campo; si la fuente no tiene un valor, el campo queda vacío (ver [SOURCE.md](SOURCE.md)).

## Uso rápido

```python
import pandas as pd
df = pd.read_csv("data/sp500.csv")
tech = df[df["gics_sector"] == "Information Technology"]
```

## Actualización

GitHub Actions ejecuta `scripts/refresh.py` cada lunes y confirma los cambios automáticamente. También puedes ejecutarlo localmente: `python3 scripts/refresh.py` (solo biblioteca estándar).

## Licencia

- **Datos** (`data/`): [CC BY 4.0](LICENSE-DATA), con atribución a Wikipedia (fuente) y a este repositorio.
- **Código**: [MIT](LICENSE), © 2026 Guangyi Zhao.

Sin afiliación ni respaldo de S&P Dow Jones Indices ni de Wikipedia; «S&P 500» es una marca de S&P Dow Jones Indices LLC, usada solo para describir los hechos registrados en los datos.
