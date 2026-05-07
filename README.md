# 📊 Risk Analytics Pipeline

> A production-style data engineering and analytics project that ingests raw customer data, runs automated risk segmentation, and delivers weekly PDF reports — all orchestrated with Apache Airflow.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org)
[![Apache Airflow](https://img.shields.io/badge/Airflow-2.8-017CEE?style=flat-square&logo=apacheairflow&logoColor=white)](https://airflow.apache.org)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=flat-square&logo=powerbi&logoColor=black)](powerbi/POWERBI_SETUP.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

---

## 🧠 What This Project Does

Most companies sit on mountains of customer data and do nothing automated with it. This pipeline changes that.

It takes the **IBM Telco Customer Churn dataset**, runs it through a full ETL pipeline, scores every customer with a rule-based churn risk model, segments them into four risk tiers, and generates a polished **PDF report every Monday morning** — automatically.

No manual queries. No copy-pasting into slides. Just a scheduled pipeline that does the work.

---

## 🏗️ Architecture

```
┌─────────────────────────┐
│   IBM Telco CSV Dataset  │
└────────────┬────────────┘
             │
             ▼
┌────────────────────────────────────────────┐
│              ETL Pipeline                  │
│  ingest → clean → transform → load         │
└────────────┬───────────────────────────────┘
             │
             ▼
┌────────────────────────┐
│  PostgreSQL Warehouse   │
│  analytics.churn_feat.. │
└────────┬───────┬────────┘
         │       │
         ▼       ▼
┌────────────┐  ┌──────────────────┐
│  Airflow   │  │  Reporting Engine │
│  Scheduler │  │  (ReportLab PDF)  │
└─────┬──────┘  └────────┬─────────┘
      │                  │
      ▼                  ▼
┌───────────────┐  ┌─────────────────────────┐
│ Risk Segments │  │ Weekly PDF Report        │
│ Low / Mod /   │  │ outputs/reports/*.pdf    │
│ High / Crit.  │  └─────────────────────────┘
└───────────────┘
```

---

## ⚙️ Tech Stack

| Tool | Purpose | Version |
|------|---------|---------|
| Python | ETL, analytics, reporting | 3.11 |
| PostgreSQL | Data warehouse | 15 |
| Apache Airflow | Pipeline orchestration | 2.8 |
| Pandas | Data processing & feature engineering | 2.2 |
| SQLAlchemy | Database ORM + upserts | 2.0 |
| ReportLab | Automated PDF report generation | 4.0 |
| Matplotlib / Seaborn | EDA charts & visualizations | latest |
| Power BI | Interactive KPI dashboard | latest |
| Docker Compose | Local Airflow + Postgres setup | latest |

---

## 🚀 Quick Start

### 1. Clone & install

```bash
git clone https://github.com/Dhwani294/risk-analytics-pipeline.git
cd risk-analytics-pipeline
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Fill in your DB credentials in .env
```

### 3. Start infrastructure

```bash
docker-compose up -d
# Spins up PostgreSQL on :5432 and Airflow on :8080
```

### 4. Initialize the database

```bash
psql -U riskuser -d riskdb -f sql/schema.sql
psql -U riskuser -d riskdb -f sql/views.sql
```

### 5. Run the full pipeline manually

```bash
python etl/ingest.py
python etl/clean.py
python etl/transform.py
python etl/load.py
python analysis/eda.py
python analysis/risk_segmentation.py
python reporting/generate_report.py
```

Or let Airflow run it for you — the DAG `churn_weekly_pipeline` fires every Monday at 6 AM.

---

## 🔐 Environment Variables

Create a `.env` file from `.env.example`. Never commit real credentials.

| Variable | Description | Example |
|----------|-------------|---------|
| `DB_HOST` | PostgreSQL host | `localhost` |
| `DB_PORT` | PostgreSQL port | `5432` |
| `DB_NAME` | Database name | `riskdb` |
| `DB_USER` | Database username | `riskuser` |
| `DB_PASSWORD` | Database password | `yourpassword` |

---

## 📁 Project Structure

```
risk-analytics-pipeline/
├── data/                   # Raw CSV dataset (not committed — see below)
├── etl/                    # Ingest, clean, transform, load scripts
├── dags/                   # Airflow DAG definition
├── analysis/               # EDA + risk segmentation
├── reporting/              # PDF report generator + templates
├── sql/                    # Schema, views, and analytical queries
├── outputs/                # Generated charts, segments, reports (gitignored)
├── tests/                  # Pytest unit tests
├── config/                 # Settings + env config
├── powerbi/                # Power BI setup guide
├── docker-compose.yml      # Local dev infrastructure
├── requirements.txt
└── .env.example
```

> **Dataset:** Download `WA_Fn-UseC_-Telco-Customer-Churn.csv` from [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) and place it in `data/`.

---

## 📈 Risk Segmentation Model

Each customer receives a **churn risk score (0–100)** based on behavioral and contractual signals:

| Signal | Score Added |
|--------|------------|
| Month-to-month contract | +40 |
| No online security | +20 |
| Tenure < 12 months | +20 |
| No tech support | +10 |
| Fiber optic internet | +10 |

Scores map to four tiers: **Low (0–25) → Moderate (26–50) → High (51–75) → Critical (76–100)**

---

## 📄 Automated Reports

Every Monday, the pipeline produces a dated PDF at `outputs/reports/weekly_churn_report_YYYY-MM-DD.pdf` containing:

- KPI summary (total customers, churn rate, revenue at risk)
- Risk segment table with revenue breakdown
- Embedded EDA charts
- Actionable recommendations per risk tier

---

## 📊 Power BI Dashboard

Connect Power BI Desktop directly to the PostgreSQL views for live KPIs.
→ See [`powerbi/POWERBI_SETUP.md`](powerbi/POWERBI_SETUP.md) for the full step-by-step guide.

Included views: `v_churn_by_segment`, `v_revenue_at_risk`, `v_monthly_trends`

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

Tests cover: data cleaning logic, feature engineering edge cases, and PDF output validation.

---

## 🔮 Future Improvements

- [ ] Add an ML churn prediction model (logistic regression / XGBoost)
- [ ] Replace rule-based scoring with model-predicted probabilities
- [ ] Add dbt for SQL transformation layer
- [ ] Deploy on AWS (RDS + MWAA + S3 for reports)
- [ ] Add CI/CD with GitHub Actions (lint + test on push)
- [ ] Email report delivery via SendGrid

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

---

## 📝 License

[MIT](LICENSE) — free to use, fork, and build on.

---

*Built as a portfolio project demonstrating end-to-end data engineering, analytics automation, and business reporting.*