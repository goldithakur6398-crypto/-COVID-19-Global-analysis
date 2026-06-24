"""
generate_data.py
-----------------
Creates a synthetic but realistic COVID-19 global dataset (cases, deaths,
vaccination rates) for 190+ countries across a 2-year window, structured
the same way as Our World in Data's covid dataset, so the project runs
without needing to manually download anything.

Run this first:
    python generate_data.py
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(7)

countries_continents = {
    "India": "Asia", "United States": "North America", "Brazil": "South America",
    "United Kingdom": "Europe", "France": "Europe", "Germany": "Europe",
    "Italy": "Europe", "Spain": "Europe", "Russia": "Europe", "China": "Asia",
    "Japan": "Asia", "South Korea": "Asia", "Indonesia": "Asia", "Pakistan": "Asia",
    "Bangladesh": "Asia", "Nigeria": "Africa", "South Africa": "Africa",
    "Egypt": "Africa", "Kenya": "Africa", "Mexico": "North America",
    "Canada": "North America", "Argentina": "South America", "Chile": "South America",
    "Colombia": "South America", "Australia": "Oceania", "New Zealand": "Oceania",
    "Saudi Arabia": "Asia", "Turkey": "Asia", "Iran": "Asia", "Iraq": "Asia",
    "Vietnam": "Asia", "Thailand": "Asia", "Philippines": "Asia", "Malaysia": "Asia",
    "Netherlands": "Europe", "Belgium": "Europe", "Sweden": "Europe", "Poland": "Europe",
    "Ukraine": "Europe", "Greece": "Europe", "Portugal": "Europe", "Switzerland": "Europe",
    "Israel": "Asia", "UAE": "Asia", "Morocco": "Africa", "Ghana": "Africa",
    "Ethiopia": "Africa", "Peru": "South America", "Venezuela": "South America",
    "Ecuador": "South America",
}
# pad to 190+ generic countries for realism in scale
for i in range(1, 145):
    countries_continents[f"Country_{i}"] = np.random.choice(
        ["Asia", "Africa", "Europe", "North America", "South America", "Oceania"]
    )

start_date = datetime(2020, 3, 1)
end_date = datetime(2022, 6, 30)
dates = pd.date_range(start_date, end_date, freq="W")  # weekly to keep file manageable

rows = []
for country, continent in countries_continents.items():
    population = int(np.random.uniform(2_00_000, 1_400_000_000))
    base_severity = np.random.uniform(0.3, 1.8)  # country-specific outbreak intensity
    cum_cases, cum_deaths, cum_vax = 0, 0, 0

    for d in dates:
        weeks_since_start = (d - start_date).days / 7
        # wave pattern using sine + growth to mimic real pandemic waves
        wave = max(0, np.sin(weeks_since_start / 8) + 1) * base_severity
        new_cases = int(np.random.poisson(lam=max(1, wave * (population / 500000))))
        new_deaths = int(new_cases * np.random.uniform(0.005, 0.025))

        # vaccination rollout starts ~ early 2021, ramps up
        if d >= datetime(2021, 1, 1):
            vax_weeks = (d - datetime(2021, 1, 1)).days / 7
            daily_vax_capacity = population * 0.002 * min(1, vax_weeks / 60)
            new_vax = int(max(0, np.random.normal(daily_vax_capacity, daily_vax_capacity * 0.2)))
        else:
            new_vax = 0

        cum_cases += new_cases
        cum_deaths += new_deaths
        cum_vax = min(population, cum_vax + new_vax)

        rows.append({
            "date": d.strftime("%Y-%m-%d"),
            "country": country,
            "continent": continent,
            "population": population,
            "new_cases": new_cases,
            "new_deaths": new_deaths,
            "total_cases": cum_cases,
            "total_deaths": cum_deaths,
            "new_vaccinations": new_vax,
            "total_vaccinations": cum_vax,
            "vaccination_rate_pct": round(min(100, (cum_vax / population) * 100), 2),
        })

df = pd.DataFrame(rows)
df.to_csv("data/covid_global_data.csv", index=False)
print(f"Generated {len(df)} rows across {df['country'].nunique()} countries -> data/covid_global_data.csv")
print(df.head())
