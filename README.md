# 🔍 Hacker News Analytics Pipeline

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Airflow](https://img.shields.io/badge/Airflow-2.10.2-017CEE?style=for-the-badge&logo=apache-airflow&logoColor=white)](https://airflow.apache.org)
[![dbt](https://img.shields.io/badge/dbt-1.5-FF694B?style=for-the-badge&logo=dbt&logoColor=white)](https://getdbt.com)
[![AWS](https://img.shields.io/badge/AWS-S3%20%7C%20Athena-232F3E?style=for-the-badge&logo=amazon-aws&logoColor=white)](https://aws.amazon.com)
## 📋 Background and Overview

Hacker News is a social news website focusing on computer science and entrepreneurship. With thousands of stories and comments posted daily, understanding community engagement patterns provides valuable insights for content strategy.

**Objective:** Build an automated data pipeline to extract, transform, and analyze Hacker News data for engagement analytics.

**Key Questions:**
- Which stories generate the highest engagement?
- How does user karma correlate with content performance?
- What are the daily activity patterns in the community?

### Architecture
```
Hacker News API → Python ETL → AWS S3 → AWS Athena → dbt → Tableau
```

### Tech Stack
| Technology | Usage |
|------------|-------|
| **Python + aiohttp** | Async extraction from Hacker News API |
| **AWS S3** | Store raw data as Parquet files |
| **AWS Athena** | Query S3 data using SQL |
| **dbt** | Transform data into analytics-ready tables |
| **Apache Airflow** | Orchestrate daily pipeline runs |
| **Tableau** | Visualize engagement metrics |

---

## 🗃️ Data Structure Overview

The pipeline processes three core entities:

| Entity | Key Fields |
|--------|------------|
| **Stories**  | id, title, score, author, url, timestamp |
| **Comments**  | id, story_id, text, author, time |
| **Users**  | username, karma, account_age, user_tier |


### dbt Models

| Layer | Model | Type | Description |
|-------|-------|------|-------------|
| **Staging** | `stg_stories` | View | Cleaned stories with timestamps |
| **Staging** | `stg_comments` | View | Comments with readable dates |
| **Staging** | `stg_users` | View | Users with karma-based tier: power_user (≥10K), active_user (≥1K), regular_user (≥100), new_user (<100) |
| **Marts** | `story_analytics` | Table | Stories + author karma + engagement score |
| **Marts** | `daily_activity` | Table | Daily comment activity metrics |


---

## 📊 Summary

![Tableau Dashboard](images/tableau_dashboard.png)

### Key Findings

| Metric | Value | Insight |
|--------|-------|---------|
| **Dominant User Tier** | Regular Users (17) | Largest contributor segment |
| **Top Story Score** | 3,644 | "Tell HN: Merry Christmas" |
| **Comment Peak** | 6K+ | Significant spike on Dec 25 |
| **Active Authors** | Growing trend | Steady increase over reporting period |

**The data reveals that holiday periods drive significant spikes in community engagement, with "Tell HN" format stories generating the highest interaction rates.**

---

## 🔎 Insights Deep Dive

### 1. User Distribution Analysis
The community follows a typical power-law distribution:
- **Power Users (20)** contribute disproportionately to content quality
- **Regular Users (17)** form the engagement base
- **New Users (9)** represent growth opportunity

### 2. Story Engagement Patterns
Top performing stories share common characteristics:
| Rank | Story | Score | Pattern |
|------|-------|-------|---------|
| 1 | Tell HN: Merry Christmas | 3,644 | Community/Holiday |
| 2 | Fabricio Bellard: Polymath | 2,857 | People Profiles |
| 3 | We invited a man into our... | 1,658 | Personal Stories |

**Insight:** Community-focused and personal narrative content outperforms technical posts.

### 3. Activity Trends
- **Daily comments** show volatility with peaks during major announcements
- **Unique authors** demonstrate steady growth, indicating healthy community expansion
- **Weekend effect** visible in engagement patterns

---



## 🛠️ Technical Setup

<details>
<summary>Click to expand setup instructions</summary>

### Prerequisites
- Docker & Docker Compose
- AWS Account (S3, Athena access)

### Quick Start
```bash
# Clone and configure
git clone https://github.com/hamzaahmedhussein/hn_data_engineering.git
cd hn_data_engineering

# Update config/config.conf with AWS credentials

# Start services
docker-compose up -d

# Access Airflow: http://localhost:8080 (airflow/airflow)
```

</details>
