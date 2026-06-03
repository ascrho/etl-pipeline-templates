# ETL Pipeline Templates

> Reusable ETL pipeline templates for multi-database extraction, dimensional modeling, and data loading — Python + SQL.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org)
[![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

---

## Overview

Production-tested patterns for building ETL pipelines that connect to multiple database engines, transform data into analytical models, and load into target systems.

## Features

- **Multi-database connectivity** — Oracle, SQL Server, PostgreSQL with a unified interface
- **Dimensional modeling** — Star schema builder with fact and dimension table generation
- **Bulk loading** — Chunked processing for datasets with millions of rows
- **Web scraping** — UF (Chilean financial index) scraper from public sources
- **Error handling** — Structured error logging and retry logic

## Pipeline Templates

### 1. Multi-Database Connector

Unified connection interface for Oracle, SQL Server, and PostgreSQL:

```python
from connectors.db_connector import DatabaseConnector

# PostgreSQL
pg = DatabaseConnector.postgres(
    host="localhost", port=5432,
    database="analytics", user="etl_user", password="***"
)
df = pg.query("SELECT * FROM trades LIMIT 100")

# Oracle
ora = DatabaseConnector.oracle(
    host="oracle-host", port=1521,
    service="MYDB", user="reader", password="***"
)
df = ora.query("SELECT * FROM customers WHERE ROWNUM <= 100")

# SQL Server
mssql = DatabaseConnector.mssql(
    host="sqlserver-host", port=1433,
    database="DW", user="etl", password="***"
)
df = mssql.query("SELECT TOP 100 * FROM fact_sales")
```

### 2. International Trade ETL (Star Schema)

Complete ETL pipeline that transforms raw trade data into an analytical star schema:

```
┌──────────────┐     ┌──────────────────┐     ┌──────────────────┐
│  PostgreSQL  │     │  Transform       │     │  Star Schema     │
│  (raw data)  │────▶│  (pandas)        │────▶│  (analytical)    │
├──────────────┤     ├──────────────────┤     ├──────────────────┤
│  JSON files  │────▶│  - Clean codes   │     │  dim_country     │
├──────────────┤     │  - Build dims    │     │  dim_hs_code     │
│  CSV files   │────▶│  - Create facts  │     │  dim_quantity    │
└──────────────┘     │  - Validate      │     │  dim_flow        │
                     └──────────────────┘     │  dim_year        │
                                              │  fact_trades     │
                                              └──────────────────┘
```

**Dimensions generated:**
- `dim_country` — ISO country codes with names and regions
- `dim_hs_code` — Harmonized System commodity classification
- `dim_quantity` — Quantity unit standardization
- `dim_flow` — Import/Export flow types
- `dim_year` — Temporal dimension
- `fact_trades` — Trade transactions with foreign keys to all dimensions

### 3. Web Scraper — Financial Index (UF)

Extracts daily UF (Unidad de Fomento) values from the Chilean tax authority:

```python
from scrapers.uf_scraper import UFScraper

scraper = UFScraper()
df = scraper.get_monthly_uf(year=2024, month=6)
# Returns: date | uf_value
```

### 4. Bulk SQL Loader

Chunked processing for loading millions of rows:

```python
from loaders.bulk_loader import BulkSQLLoader

loader = BulkSQLLoader(connection=pg, chunk_size=100_000)
loader.load_from_file(
    filepath="data/large_export.sql",
    target_table="staging.raw_trades",
    on_conflict="replace"
)
# Processes in 100K-row chunks with progress tracking
```

## Project Structure

```
etl-pipeline-templates/
├── connectors/
│   ├── db_connector.py          # Multi-DB unified connector
│   └── connection_config.py     # Configuration management
├── transformers/
│   ├── star_schema_builder.py   # Dimensional model builder
│   └── data_cleaner.py          # Data cleaning utilities
├── loaders/
│   └── bulk_loader.py           # Chunked bulk loading
├── scrapers/
│   └── uf_scraper.py            # UF financial index scraper
├── sql/
│   ├── create_trades.sql        # Trade table DDL
│   └── create_dimensions.sql    # Dimension table DDL
├── config/
│   └── .env.example             # Environment configuration
├── requirements.txt
└── README.md
```

## Setup

```bash
git clone https://github.com/ascrho/etl-pipeline-templates.git
cd etl-pipeline-templates
pip install -r requirements.txt
cp config/.env.example config/.env
```

### Requirements

```
pandas>=2.0
sqlalchemy>=2.0
psycopg2-binary>=2.9
oracledb>=2.0
pymssql>=2.2
requests>=2.31
beautifulsoup4>=4.12
python-dotenv>=1.0
```

## Technologies

| Component | Technology |
|-----------|-----------|
| Language | Python 3.10+ |
| Data Processing | pandas, SQLAlchemy |
| Databases | PostgreSQL, Oracle, SQL Server |
| Web Scraping | requests, BeautifulSoup |
| Configuration | python-dotenv |

## License

MIT License

## Author

**Marcos Quintero** — Data Engineer  
[GitHub](https://github.com/MarcosQuintero) | [LinkedIn](https://www.linkedin.com/in/marcosquinterero-dataengineer/)
