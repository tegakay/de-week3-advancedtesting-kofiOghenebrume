

# SHOPLink ETL - Week 3 Project

Lightweight ETL pipeline to read SHOPLink order data (JSON), validate and transform records, analyze for revenue/payment metrics, and export cleaned/aggregated output.

## Contents
- order_pipeline/ — package containing Reader, Validator, Transformer, Analyzer, Exporter, ProductEntry, and pipeline orchestration
- tests/ — pytest-based unit and integration tests
- shoplink.json — sample input data
- shoplink_clean.json — output file produced by the exporter

## Requirements
- Python 3.9+
- pytest (for running tests)

Recommended to use a virtual environment:
- Windows (PowerShell)
  - python -m venv .venv
  - .venv\Scripts\Activate.ps1
  - pip install -r requirements.txt 



## Run tests
From the repo root folder:
- pytest tests/


## Project structure 
- reader.py — reads input JSON and yields rows
- validator.py — validates/filters raw rows
- transformer.py — normalizes and transforms validated rows
- analyzer.py — computes aggregates (total_revenue, average_revenue, totals by status)
- exporter.py — writes cleaned/aggregated JSON output
- product.py — ProductEntry dataclass used for typed records
- pipeline.py — SHOPLinkETL orchestration class that composes components and runs ETL


