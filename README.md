# 🌍 Global COVID-19 Data — Exploratory Data Analysis (EDA)

A comprehensive data analysis project exploring global COVID-19 trends, regional patterns, vaccination impact, and socioeconomic factors using Python.

---

## 🧠 Problem Statement

COVID-19 was one of the most impactful global health crises in modern history. This project dives deep into pandemic data across **20 countries** from **January 2020 to December 2022**, uncovering trends in case growth, mortality, vaccination rollouts, and how factors like GDP influenced outcomes.

---

## 📁 Project Structure

```
covid-eda/
│
├── data/
│   └── covid_global.csv          # Dataset (720 records, 20 countries x 36 months)
│
├── src/
│   └── covid_eda.py              # Full EDA pipeline
│
├── outputs/
│   ├── 01_global_trends.png      # Cases & deaths over time
│   ├── 02_top10_countries.png    # Top 10 countries comparison
│   ├── 03_regional_analysis.png  # Region-wise breakdown
│   ├── 04_vaccination_impact.png # Vaccination vs deaths scatter
│   └── 05_socioeconomic_analysis.png  # GDP vs CFR + heatmap
│
└── README.md
```

---

## 📊 Dataset Overview

| Column | Description |
|---|---|
| Date | Monthly timestamp (Jan 2020 – Dec 2022) |
| Country | Country name (20 countries) |
| Region | Geographic region |
| Population | Country population |
| GDP_per_capita | GDP per capita (USD) |
| New_Cases | New cases in that month |
| New_Deaths | New deaths in that month |
| Total_Cases | Cumulative confirmed cases |
| Total_Deaths | Cumulative deaths |
| Vaccination_Pct | % of population vaccinated |
| Cases_per_Million | Cases normalized per million |
| Deaths_per_Million | Deaths normalized per million |
| CFR_Pct | Case fatality rate (%) |

- **Records:** 720 (20 countries × 36 months)
- **Coverage:** Americas, Europe, Asia, Africa, Oceania

---

## 🔍 Key EDA Insights

### 📈 Global Trends
- Cases peaked in **early 2022** during the Omicron wave
- Death rates showed a lag of ~2-4 weeks behind case surges
- Multiple distinct waves visible across 2020, 2021, 2022

### 🌎 Top Countries
- **USA, India, Brazil** consistently had the highest total case counts
- When normalized per million, European nations often ranked higher

### 🗺️ Regional Patterns
- **Americas** had the largest share of global cases
- **Africa** had relatively lower reported cases but limited testing capacity
- **Europe** showed the highest average CFR in early waves

### 💉 Vaccination Impact
- Clear negative correlation between vaccination rate and deaths per million
- Countries that vaccinated early showed significantly lower death rates in 2022
- Japan and South Korea achieved high vaccination rates with low mortality

### 💰 Socioeconomic Factors
- **Higher GDP countries** had better healthcare infrastructure → lower CFR
- Some low-GDP countries showed high CFR, reflecting limited medical access
- GDP alone doesn't fully explain outcomes — policy response also mattered

---

## 📈 Visualizations

### Global Trends (Cases & Deaths)
![Global Trends](outputs/01_global_trends.png)

### Top 10 Countries
![Top 10](outputs/02_top10_countries.png)

### Regional Analysis
![Regional](outputs/03_regional_analysis.png)

### Vaccination Impact
![Vaccination](outputs/04_vaccination_impact.png)

### Socioeconomic Analysis
![Socioeconomic](outputs/05_socioeconomic_analysis.png)

---

## ⚙️ How to Run

```bash
# Clone the repository
git clone https://github.com/yourusername/covid-eda.git
cd covid-eda

# Install dependencies
pip install pandas numpy matplotlib seaborn

# Run EDA
python src/covid_eda.py
```

---

## 🛠️ Tech Stack

- **Python 3.x**
- **Pandas** — Data manipulation & aggregation
- **NumPy** — Numerical operations
- **Matplotlib** — Custom charts & time series plots
- **Seaborn** — Statistical visualizations & heatmaps

---

## 💡 Conclusions

1. **Vaccination was the single most impactful intervention** — countries with faster rollouts saw sharper drops in mortality
2. **Wave patterns were global but timing varied** by region — showing how interconnected global health is
3. **Wealth and healthcare access** were strong predictors of survival outcomes
4. **Data normalization matters** — raw case counts favor large countries; per-million metrics give fairer comparisons

---

## 🙋 Author

**Raghu**  
B.Tech — Computer Science & Data Science  
Vidya Jyothi Institute of Technology, Hyderabad  

---

⭐ If you found this project useful, consider starring the repository!
