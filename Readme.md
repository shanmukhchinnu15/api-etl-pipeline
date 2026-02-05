# API Incremental ETL Pipeline

## Overview
This project demonstrates an end-to-end incremental ETL pipeline using:
- REST API
- Pandas
- SQLite
- Apache Airflow

## Pipeline Flow
API → Pagination → Incremental Filter → Pandas Transform → SQL Load → Airflow Schedule

## Key Features
- Paginated API ingestion
- Incremental loading using last loaded ID
- Idempotent pipeline design
- Airflow orchestration

## How to Run
1. Install dependencies
2. Run ETL scripts or Airflow DAG
