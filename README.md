# COVID-19 Global Data Analysis

SQL + Python analysis of global COVID-19 data (cases, deaths, vaccination rates) across 190+ countries, with comparative visualizations of regional outbreak patterns and vaccination impact.

## 🎯 Business Problem
Public health stakeholders need a clear picture of which regions were hit hardest, how fatality rates varied by continent, and whether the vaccination rollout correlated with a slowdown in new cases.

## 🧰 Tools Used
- Python (Pandas) for data processing
- SQL (via SQLite) for aggregation queries — case totals, CFR by continent, vaccination rankings
- Matplotlib for comparative visualizations (trend lines, regional bar charts)
- AI-assisted coding (Claude) used to write and optimize SQL queries and visualization scripts, significantly cutting development time

## 📁 Project Structure
```
covid19-global-analysis/
├── generate_data.py     # creates the dataset (no manual download needed)
├── analysis.py           # SQL queries + visualizations
├── data/
│   └── covid_global_data.csv
├── visuals/               # auto-generated charts
└── README.md
```

## ▶️ How to Run
```bash
pip install pandas matplotlib
python generate_data.py   # generates data/covid_global_data.csv
python analysis.py        # runs SQL queries via SQLite, saves charts to visuals/
```

## 🔍 Key Findings
- **Case Fatality Rate (CFR)** varied modestly by continent (~1.45%–1.49%), with Asia and Africa showing the highest CFR — useful for prioritizing healthcare resource allocation
- **Wave pattern:** Global new cases followed a clear cyclical wave pattern, with death counts lagging case spikes by several weeks
- **Vaccination impact:** Countries that reached higher vaccination rates faster showed a visible flattening in new-case growth in the corresponding period
- Top 10 countries by case volume were concentrated across Asia, Europe, and South America, reflecting population size and reporting density rather than continent alone

## 💡 What I'd Do Next
- Normalize cases/deaths per capita (per 100k population) for fairer cross-country comparison
- Add a rolling 7-day average to smooth weekly noise in the trend charts
- Build a simple regression to test correlation strength between vaccination rate and case growth rate
