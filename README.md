# 🛒 Sales ETL Pipeline (API → PostgreSQL)

A production-style **ETL (Extract, Transform, Load) pipeline** that ingests product sales data from a public API, enforces a clean schema, and loads it into a PostgreSQL database.

This project is designed as a **portfolio-ready data engineering project**, following industry best practices: modular code, logging, schema enforcement, idempotent table creation, and clear separation of concerns.

---

## 🚀 Project Overview

**Data Source**

* Public REST API: `https://fakestoreapi.com/products`

**Pipeline Stages**

1. **Extract** – Fetch raw JSON data from the API
2. **Transform** – Clean data, enforce schema, handle missing values
3. **Load** – Create tables if needed and load data into PostgreSQL

---

## 🧱 Architecture

```
sales_etl/
│
├── main.py              # Orchestrates the ETL pipeline
├── extract.py           # API data extraction logic
├── transform.py         # Data cleaning & schema enforcement
├── load.py              # PostgreSQL loading logic
├── config.py            # Configuration (DB connection)
├── requirements.txt     # Python dependencies
│
├── utils/
│   ├── __init__.py
│   └── logger.py        # Centralized logging configuration
│
└── README.md            # Project documentation
```

---

## 🧠 Key Features

* ✅ Modular ETL design (extract / transform / load)
* ✅ Centralized structured logging
* ✅ Schema enforcement with explicit data types
* ✅ Graceful error handling
* ✅ Idempotent table creation (`CREATE TABLE IF NOT EXISTS`)
* ✅ Production-style PostgreSQL integration

---

## 🗄️ Database Schema

**Table:** `products_staging`

| Column       | Type    | Description              |
| ------------ | ------- | ------------------------ |
| id           | INTEGER | Product ID (primary key) |
| title        | TEXT    | Product name             |
| price        | NUMERIC | Product price            |
| category     | TEXT    | Product category         |
| rating_rate  | NUMERIC | Average rating           |
| rating_count | INTEGER | Number of ratings        |

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/sales-etl-pipeline.git
cd sales-etl-pipeline
```

### 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE sales_etl;
```

Update `config.py`:

```python
DB_URL = "postgresql://postgres:password@localhost:5432/sales_etl"
```

---

## ▶️ Running the Pipeline

```bash
python main.py
```

### Expected Output

```
INFO - ===== ETL Pipeline Started =====
INFO - Successfully extracted 20 records.
INFO - Transformation completed. 20 items processed.
INFO - Connected to database successfully.
INFO - Table 'products_staging' is ready.
INFO - Loaded 20 records into 'products_staging'.
INFO - ===== ETL Pipeline Completed Successfully =====
```

---

## 🔍 Verifying the Data

```sql
SELECT COUNT(*) FROM products_staging;
SELECT * FROM products_staging LIMIT 5;
```

---

## 🧪 Possible Enhancements

* 🔁 UPSERT logic (`ON CONFLICT DO UPDATE`)
* 📊 Data quality checks (nulls, ranges)
* 🧪 Unit tests for transformations
* 🐳 Docker & Docker Compose setup
* ☁️ Cloud deployment (AWS RDS / GCP Cloud SQL)

---

## 🎯 Why This Project Matters

This project demonstrates:

* Real-world ETL architecture
* Production-grade PostgreSQL loading
* Debugging of real integration issues
* Clear, maintainable code structure

It reflects the type of work performed by **Data Engineers** in production environments.

---

## 👤 Author

**Samwel Ngugi**
Aspiring Data Engineer | ETL | SQL | Python

---

⭐ If you found this project useful, feel free to star the repository!
# sales-etl-pipeline
