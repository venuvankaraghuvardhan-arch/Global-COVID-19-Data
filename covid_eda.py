# ============================================================
# Global COVID-19 Data — Exploratory Data Analysis (EDA)
# Author: Data Science Project
# Description: In-depth analysis of global COVID-19 trends,
#              mortality rates, vaccination impact & more
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

plt.rcParams['figure.figsize'] = (14, 7)
plt.rcParams['font.size'] = 12
sns.set_style("whitegrid")

# ─────────────────────────────────────────────────────────────
# STEP 1: Generate Realistic COVID-19 Dataset
# ─────────────────────────────────────────────────────────────
np.random.seed(42)

countries = {
    'USA':           {'pop': 331e6,  'gdp': 63000, 'region': 'Americas'},
    'India':         {'pop': 1380e6, 'gdp': 2100,  'region': 'Asia'},
    'Brazil':        {'pop': 213e6,  'gdp': 7700,  'region': 'Americas'},
    'Russia':        {'pop': 145e6,  'gdp': 11000, 'region': 'Europe'},
    'UK':            {'pop': 67e6,   'gdp': 40000, 'region': 'Europe'},
    'France':        {'pop': 67e6,   'gdp': 42000, 'region': 'Europe'},
    'Germany':       {'pop': 83e6,   'gdp': 46000, 'region': 'Europe'},
    'Italy':         {'pop': 60e6,   'gdp': 31000, 'region': 'Europe'},
    'Spain':         {'pop': 47e6,   'gdp': 27000, 'region': 'Europe'},
    'South Africa':  {'pop': 59e6,   'gdp': 6000,  'region': 'Africa'},
    'Nigeria':       {'pop': 211e6,  'gdp': 2100,  'region': 'Africa'},
    'Mexico':        {'pop': 130e6,  'gdp': 9900,  'region': 'Americas'},
    'Indonesia':     {'pop': 274e6,  'gdp': 4300,  'region': 'Asia'},
    'Pakistan':      {'pop': 225e6,  'gdp': 1500,  'region': 'Asia'},
    'Argentina':     {'pop': 45e6,   'gdp': 9900,  'region': 'Americas'},
    'Japan':         {'pop': 126e6,  'gdp': 40000, 'region': 'Asia'},
    'South Korea':   {'pop': 52e6,   'gdp': 31000, 'region': 'Asia'},
    'Australia':     {'pop': 26e6,   'gdp': 55000, 'region': 'Oceania'},
    'Canada':        {'pop': 38e6,   'gdp': 46000, 'region': 'Americas'},
    'Turkey':        {'pop': 85e6,   'gdp': 9500,  'region': 'Europe'},
}

# Date range: Jan 2020 – Dec 2022 (monthly)
dates = pd.date_range('2020-01-01', '2022-12-01', freq='MS')

rows = []
for country, meta in countries.items():
    pop        = meta['pop']
    gdp        = meta['gdp']
    region     = meta['region']
    base_cfr   = np.random.uniform(0.008, 0.025)   # case fatality rate
    vax_start  = np.random.randint(10, 16)           # month index vaccination begins
    vax_speed  = np.random.uniform(0.02, 0.06)       # monthly vax rate

    cumulative_cases  = 0
    cumulative_deaths = 0
    vax_pct           = 0.0

    for i, date in enumerate(dates):
        # Wave multiplier (simulate waves)
        wave = 1 + 2.5 * np.abs(np.sin(i * np.pi / 8 + np.random.uniform(0, 1)))
        new_cases  = int(pop * np.random.uniform(0.0003, 0.004) * wave)
        cfr_adj    = base_cfr * max(0.3, 1 - vax_pct * 0.8)
        new_deaths = int(new_cases * cfr_adj * np.random.uniform(0.85, 1.15))
        cumulative_cases  += new_cases
        cumulative_deaths += new_deaths

        # Vaccination
        if i >= vax_start:
            vax_pct = min(vax_pct + vax_speed * np.random.uniform(0.7, 1.3), 0.92)

        rows.append({
            'Date':              date,
            'Country':           country,
            'Region':            region,
            'Population':        pop,
            'GDP_per_capita':    gdp,
            'New_Cases':         max(new_cases, 0),
            'New_Deaths':        max(new_deaths, 0),
            'Total_Cases':       cumulative_cases,
            'Total_Deaths':      cumulative_deaths,
            'Vaccination_Pct':   round(vax_pct * 100, 2),
            'Cases_per_Million': round(cumulative_cases / pop * 1e6, 1),
            'Deaths_per_Million':round(cumulative_deaths / pop * 1e6, 1),
            'CFR_Pct':           round(cumulative_deaths / max(cumulative_cases,1) * 100, 3),
        })

df = pd.DataFrame(rows)
df.to_csv('/home/claude/covid-eda/data/covid_global.csv', index=False)
print(f"✅ Dataset created: {df.shape}")
print(df.head())

# ─────────────────────────────────────────────────────────────
# STEP 2: Basic Stats
# ─────────────────────────────────────────────────────────────
print("\n📊 Dataset Summary:")
print(df.describe().round(2))
print(f"\nDate range: {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"Countries : {df['Country'].nunique()}")
print(f"Regions   : {df['Region'].unique()}")

# ─────────────────────────────────────────────────────────────
# PLOT 1: Global Overview — Cases & Deaths Over Time
# ─────────────────────────────────────────────────────────────
global_monthly = df.groupby('Date')[['New_Cases','New_Deaths']].sum().reset_index()

fig, axes = plt.subplots(2, 1, figsize=(16, 10), sharex=True)
fig.suptitle('Global COVID-19 Trends (2020–2022)', fontsize=16, fontweight='bold')

axes[0].fill_between(global_monthly['Date'], global_monthly['New_Cases'],
                     color='#3498db', alpha=0.7)
axes[0].plot(global_monthly['Date'], global_monthly['New_Cases'], color='#2980b9', lw=2)
axes[0].set_title('Monthly New Cases (Global)')
axes[0].set_ylabel('New Cases')
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x/1e6:.1f}M'))

axes[1].fill_between(global_monthly['Date'], global_monthly['New_Deaths'],
                     color='#e74c3c', alpha=0.7)
axes[1].plot(global_monthly['Date'], global_monthly['New_Deaths'], color='#c0392b', lw=2)
axes[1].set_title('Monthly New Deaths (Global)')
axes[1].set_ylabel('New Deaths')
axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x/1e3:.0f}K'))

plt.tight_layout()
plt.savefig('/home/claude/covid-eda/outputs/01_global_trends.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n✅ Plot 1 saved: Global Trends")

# ─────────────────────────────────────────────────────────────
# PLOT 2: Top 10 Countries by Total Cases (latest snapshot)
# ─────────────────────────────────────────────────────────────
latest = df[df['Date'] == df['Date'].max()].copy()
top10_cases  = latest.nlargest(10, 'Total_Cases')
top10_deaths = latest.nlargest(10, 'Total_Deaths')

fig, axes = plt.subplots(1, 2, figsize=(18, 7))
fig.suptitle('Top 10 Countries — Total Cases & Deaths (End 2022)', fontsize=15, fontweight='bold')

colors = sns.color_palette("Reds_r", 10)
axes[0].barh(top10_cases['Country'], top10_cases['Total_Cases']/1e6,
             color=colors, edgecolor='black')
axes[0].set_title('Total Cases (Millions)')
axes[0].set_xlabel('Total Cases (Millions)')
axes[0].invert_yaxis()
for i, (val, country) in enumerate(zip(top10_cases['Total_Cases'], top10_cases['Country'])):
    axes[0].text(val/1e6 + 0.5, i, f'{val/1e6:.1f}M', va='center', fontsize=9)

colors2 = sns.color_palette("Oranges_r", 10)
axes[1].barh(top10_deaths['Country'], top10_deaths['Total_Deaths']/1e3,
             color=colors2, edgecolor='black')
axes[1].set_title('Total Deaths (Thousands)')
axes[1].set_xlabel('Total Deaths (Thousands)')
axes[1].invert_yaxis()
for i, (val, country) in enumerate(zip(top10_deaths['Total_Deaths'], top10_deaths['Country'])):
    axes[1].text(val/1e3 + 0.5, i, f'{val/1e3:.0f}K', va='center', fontsize=9)

plt.tight_layout()
plt.savefig('/home/claude/covid-eda/outputs/02_top10_countries.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Plot 2 saved: Top 10 Countries")

# ─────────────────────────────────────────────────────────────
# PLOT 3: Region-wise Analysis
# ─────────────────────────────────────────────────────────────
region_latest = latest.groupby('Region').agg(
    Total_Cases=('Total_Cases','sum'),
    Total_Deaths=('Total_Deaths','sum'),
    Avg_CFR=('CFR_Pct','mean'),
    Avg_Vaccination=('Vaccination_Pct','mean')
).reset_index()

fig, axes = plt.subplots(1, 3, figsize=(20, 6))
fig.suptitle('COVID-19 Regional Analysis', fontsize=15, fontweight='bold')

pal = sns.color_palette("Set2", len(region_latest))

axes[0].pie(region_latest['Total_Cases'], labels=region_latest['Region'],
            autopct='%1.1f%%', colors=pal, startangle=140)
axes[0].set_title('Share of Total Cases by Region')

sns.barplot(data=region_latest, x='Region', y='Avg_CFR', ax=axes[1],
            palette='Reds', edgecolor='black', hue='Region', legend=False)
axes[1].set_title('Average Case Fatality Rate (%) by Region')
axes[1].set_ylabel('CFR (%)')
axes[1].tick_params(axis='x', rotation=20)

sns.barplot(data=region_latest, x='Region', y='Avg_Vaccination', ax=axes[2],
            palette='Greens', edgecolor='black', hue='Region', legend=False)
axes[2].set_title('Average Vaccination Rate (%) by Region')
axes[2].set_ylabel('Vaccinated (%)')
axes[2].tick_params(axis='x', rotation=20)

plt.tight_layout()
plt.savefig('/home/claude/covid-eda/outputs/03_regional_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Plot 3 saved: Regional Analysis")

# ─────────────────────────────────────────────────────────────
# PLOT 4: Vaccination vs Deaths — Scatter
# ─────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(18, 7))
fig.suptitle('Vaccination Impact Analysis', fontsize=15, fontweight='bold')

region_colors = {'Americas':'#e74c3c','Asia':'#3498db','Europe':'#2ecc71',
                 'Africa':'#f39c12','Oceania':'#9b59b6'}

for _, row in latest.iterrows():
    color = region_colors.get(row['Region'], 'gray')
    axes[0].scatter(row['Vaccination_Pct'], row['Deaths_per_Million'],
                    color=color, s=row['Population']/2e6+30, alpha=0.7, edgecolors='black', lw=0.5)

axes[0].set_xlabel('Vaccination Rate (%)')
axes[0].set_ylabel('Deaths per Million')
axes[0].set_title('Vaccination Rate vs Deaths per Million\n(bubble size = population)')
for region, color in region_colors.items():
    axes[0].scatter([], [], color=color, label=region, s=80)
axes[0].legend(title='Region', fontsize=9)

# Vaccination over time — selected countries
selected = ['USA', 'India', 'UK', 'Brazil', 'South Africa', 'Japan']
vax_time = df[df['Country'].isin(selected)].copy()
for country in selected:
    data = vax_time[vax_time['Country'] == country]
    axes[1].plot(data['Date'], data['Vaccination_Pct'], marker='o', markersize=3,
                 label=country, linewidth=2)
axes[1].set_title('Vaccination Rollout Over Time\n(Selected Countries)')
axes[1].set_xlabel('Date')
axes[1].set_ylabel('Population Vaccinated (%)')
axes[1].legend(fontsize=9)
axes[1].set_ylim(0, 100)

plt.tight_layout()
plt.savefig('/home/claude/covid-eda/outputs/04_vaccination_impact.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Plot 4 saved: Vaccination Impact")

# ─────────────────────────────────────────────────────────────
# PLOT 5: GDP vs Case Fatality Rate
# ─────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(18, 7))
fig.suptitle('Socioeconomic Factors & COVID-19 Outcomes', fontsize=15, fontweight='bold')

for _, row in latest.iterrows():
    color = region_colors.get(row['Region'], 'gray')
    axes[0].scatter(row['GDP_per_capita'], row['CFR_Pct'],
                    color=color, s=120, alpha=0.8, edgecolors='black', lw=0.5)
    axes[0].annotate(row['Country'], (row['GDP_per_capita'], row['CFR_Pct']),
                     fontsize=7, ha='left', alpha=0.7)

axes[0].set_xlabel('GDP per Capita (USD)')
axes[0].set_ylabel('Case Fatality Rate (%)')
axes[0].set_title('GDP per Capita vs Case Fatality Rate')
for region, color in region_colors.items():
    axes[0].scatter([], [], color=color, label=region, s=80)
axes[0].legend(title='Region', fontsize=9)

# Heatmap: monthly cases for top 8 countries
top8 = latest.nlargest(8, 'Total_Cases')['Country'].tolist()
heatmap_data = df[df['Country'].isin(top8)].copy()
heatmap_data['Month'] = heatmap_data['Date'].dt.to_period('Q').astype(str)
pivot = heatmap_data.groupby(['Country','Month'])['New_Cases'].sum().unstack()
sns.heatmap(pivot/1e6, cmap='YlOrRd', ax=axes[1], linewidths=0.3,
            fmt='.1f', annot=True, annot_kws={'size':7})
axes[1].set_title('New Cases by Quarter — Top 8 Countries (Millions)')
axes[1].set_xlabel('Quarter')
axes[1].tick_params(axis='x', rotation=30)

plt.tight_layout()
plt.savefig('/home/claude/covid-eda/outputs/05_socioeconomic_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Plot 5 saved: Socioeconomic Analysis")

# ─────────────────────────────────────────────────────────────
# STEP 3: Key Statistics Summary
# ─────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("📋 KEY INSIGHTS SUMMARY")
print("="*55)
total_cases  = latest['Total_Cases'].sum()
total_deaths = latest['Total_Deaths'].sum()
avg_vax      = latest['Vaccination_Pct'].mean()
highest_cfr  = latest.nlargest(1,'CFR_Pct')[['Country','CFR_Pct']].values[0]
lowest_cfr   = latest.nsmallest(1,'CFR_Pct')[['Country','CFR_Pct']].values[0]
most_vax     = latest.nlargest(1,'Vaccination_Pct')[['Country','Vaccination_Pct']].values[0]

print(f"Total Cases  (Global): {total_cases/1e9:.2f} Billion")
print(f"Total Deaths (Global): {total_deaths/1e6:.2f} Million")
print(f"Avg Vaccination Rate : {avg_vax:.1f}%")
print(f"Highest CFR : {highest_cfr[0]} ({highest_cfr[1]:.2f}%)")
print(f"Lowest CFR  : {lowest_cfr[0]} ({lowest_cfr[1]:.2f}%)")
print(f"Most Vaccinated: {most_vax[0]} ({most_vax[1]:.1f}%)")
print("\n🎉 All EDA complete! Check outputs/ folder.")
