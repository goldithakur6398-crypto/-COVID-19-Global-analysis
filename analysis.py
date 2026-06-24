"""
analysis.py
------------
COVID-19 Global Data Analysis
Loads data into SQLite, runs SQL queries for aggregation, then visualizes
with Matplotlib. Run after generate_data.py:
    python analysis.py
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

plt.rcParams["figure.figsize"] = (11, 6)

# ---------- 1. Load into SQLite ----------
df = pd.read_csv("data/covid_global_data.csv", parse_dates=["date"])
conn = sqlite3.connect(":memory:")
df.to_sql("covid", conn, index=False, if_exists="replace")

# ---------- 2. SQL: Top 10 countries by total cases (latest snapshot) ----------
query_top_cases = """
SELECT country, continent, MAX(total_cases) AS total_cases, MAX(total_deaths) AS total_deaths
FROM covid
GROUP BY country
ORDER BY total_cases DESC
LIMIT 10;
"""
top_cases = pd.read_sql(query_top_cases, conn)
print("Top 10 countries by total cases:\n", top_cases)

plt.figure()
plt.barh(top_cases["country"], top_cases["total_cases"], color="indianred")
plt.gca().invert_yaxis()
plt.title("Top 10 Countries by Total COVID-19 Cases")
plt.xlabel("Total Cases")
plt.gca().xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
plt.tight_layout()
plt.savefig("visuals/top10_cases.png", dpi=150)
plt.close()

# ---------- 3. SQL: Case fatality rate by continent ----------
query_cfr = """
SELECT continent,
       SUM(total_deaths_latest) AS deaths,
       SUM(total_cases_latest) AS cases,
       ROUND(100.0 * SUM(total_deaths_latest) / SUM(total_cases_latest), 3) AS cfr_pct
FROM (
    SELECT country, continent,
           MAX(total_cases) AS total_cases_latest,
           MAX(total_deaths) AS total_deaths_latest
    FROM covid GROUP BY country
)
GROUP BY continent
ORDER BY cfr_pct DESC;
"""
cfr = pd.read_sql(query_cfr, conn)
print("\nCase Fatality Rate (%) by continent:\n", cfr)

plt.figure()
plt.bar(cfr["continent"], cfr["cfr_pct"], color="darkorange")
plt.title("Case Fatality Rate (%) by Continent")
plt.ylabel("CFR (%)")
plt.tight_layout()
plt.savefig("visuals/cfr_by_continent.png", dpi=150)
plt.close()

# ---------- 4. Global trend over time ----------
query_trend = """
SELECT date, SUM(new_cases) AS global_new_cases, SUM(new_deaths) AS global_new_deaths
FROM covid GROUP BY date ORDER BY date;
"""
trend = pd.read_sql(query_trend, conn, parse_dates=["date"])

fig, ax1 = plt.subplots()
ax1.plot(trend["date"], trend["global_new_cases"], color="steelblue", label="New Cases")
ax1.set_ylabel("Weekly New Cases", color="steelblue")
ax2 = ax1.twinx()
ax2.plot(trend["date"], trend["global_new_deaths"], color="crimson", label="New Deaths")
ax2.set_ylabel("Weekly New Deaths", color="crimson")
plt.title("Global COVID-19 Wave Pattern: Cases vs Deaths Over Time")
fig.tight_layout()
plt.savefig("visuals/global_trend.png", dpi=150)
plt.close()

# ---------- 5. Vaccination rollout impact ----------
query_vax = """
SELECT date, AVG(vaccination_rate_pct) AS avg_vax_rate, SUM(new_cases) AS global_new_cases
FROM covid GROUP BY date ORDER BY date;
"""
vax = pd.read_sql(query_vax, conn, parse_dates=["date"])

fig, ax1 = plt.subplots()
ax1.plot(vax["date"], vax["global_new_cases"], color="steelblue", label="New Cases")
ax1.set_ylabel("Weekly New Cases", color="steelblue")
ax2 = ax1.twinx()
ax2.plot(vax["date"], vax["avg_vax_rate"], color="seagreen", label="Avg Vaccination Rate (%)")
ax2.set_ylabel("Avg Vaccination Rate (%)", color="seagreen")
plt.title("Vaccination Rollout vs New Case Trend")
fig.tight_layout()
plt.savefig("visuals/vaccination_vs_cases.png", dpi=150)
plt.close()

# ---------- 6. Top 10 vaccination rates (latest) ----------
query_top_vax = """
SELECT country, MAX(vaccination_rate_pct) AS vax_rate
FROM covid GROUP BY country ORDER BY vax_rate DESC LIMIT 10;
"""
top_vax = pd.read_sql(query_top_vax, conn)
print("\nTop 10 countries by vaccination rate:\n", top_vax)

plt.figure()
plt.barh(top_vax["country"], top_vax["vax_rate"], color="seagreen")
plt.gca().invert_yaxis()
plt.title("Top 10 Countries by Vaccination Rate (%)")
plt.xlabel("Vaccination Rate (%)")
plt.tight_layout()
plt.savefig("visuals/top10_vaccination.png", dpi=150)
plt.close()

print("\nAll charts saved to visuals/ folder.")
conn.close()
