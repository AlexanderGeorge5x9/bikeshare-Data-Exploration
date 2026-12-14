# 🚲 US Bikeshare Interactive CLI Explorer

> Interactive Python command-line analytics tool across 900,000 bike-share trips in Chicago, NYC, and Washington.

![Python](https://img.shields.io/badge/Python-3.x_CLI-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas_2.x-Verified-22C55E?style=flat-square&logo=pandas&logoColor=white)

![🚲 US Bikeshare Interactive CLI Explorer](assets/hero_visual.png)

## 📌 Overview
An interactive Python terminal application that lets users filter and explore US bikeshare ridership patterns across Chicago, New York City, and Washington, D.C., complete with on-demand raw-data pagination.

## 📊 Key Metrics & Findings
| Metric | Value |
| :--- | :--- |
| **Total Trips Across 3 Cities** | 900,000 |
| **Avg Trip Duration — Washington** | 20.6 min |
| **Avg Trip Duration — Chicago** | 15.6 min |
| **Avg Trip Duration — NYC** | 15.0 min |

## 🏗️ Workflow Architecture
```mermaid
flowchart LR
    A[Interactive CLI<br/>City / Month / Day] --> B[load_data<br/>CSV + Datetime Filter]
    B --> C[time_stats<br/>Peak Month / Day / Hour]
    B --> D[station_stats<br/>Top Stations & Routes]
    B --> E[trip_duration_stats<br/>Total & Mean Travel Time]
    B --> F[user_stats<br/>Subscribers, Gender, Birth Year]
```

## 🔧 Code Quality & Fixes Applied
- **Fixed Case-Sensitivity Crashes:** Normalized `city`, `month`, and `day` inputs with `.strip().lower()` so inputs like `'Chicago'` or `'January'` no longer raise `KeyError`/`ValueError`.
- **Fixed Pandas 2.x `TypeError`:** Updated `int(common_Birth_Year)` to `int(valid_years.mode().iloc[0])`.
- **Fixed Logic & Prompt Bugs:** Corrected `time_stats` to report most frequent `day_of_week` (instead of ISO week number) and polished CLI prompt typos.

## 📂 Repository Structure
```text
bikeshare-Data-Exploration/
├── assets/hero_visual.png
├── bikeshare.py
├── chicago.csv
├── new_york_city.csv
├── washington.csv
└── README.md
```

## 🚀 Quick Start
```bash
pip install pandas numpy
python bikeshare.py
```
