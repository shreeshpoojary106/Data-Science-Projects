import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

sns.set_theme(style="whitegrid", palette="viridis")
plt.rcParams["figure.dpi"] = 110
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.labelsize"] = 11

DATA_DIR = "../data"

def human_format(num, _pos=None):
    """Format large numbers as 1.2M / 3.4K for axis ticks."""
    num = float(num)
    for unit in ["", "K", "M", "B"]:
        if abs(num) < 1000:
            return f"{num:.0f}{unit}"
        num /= 1000
    return f"{num:.1f}T"



country_latest = pd.read_csv(r"C:\Users\Shreesh Poojary\Shree Code\Projects\Data Analytics\Covid-19/country_wise_latest.csv",engine="python")
daily_full = pd.read_csv(r"C:\Users\Shreesh Poojary\Shree Code\Projects\Data Analytics\Covid-19/covid_19_clean_complete.csv", parse_dates=["Date"],engine="python")
day_wise = pd.read_csv(r"C:\Users\Shreesh Poojary\Shree Code\Projects\Data Analytics\Covid-19/day_wise.csv", parse_dates=["Date"],engine="python")
full_grouped = pd.read_csv(r"C:\Users\Shreesh Poojary\Shree Code\Projects\Data Analytics\Covid-19/full_grouped.csv", parse_dates=["Date"],engine="python")
worldometer = pd.read_csv(r"C:\Users\Shreesh Poojary\Shree Code\Projects\Data Analytics\Covid-19/worldometer_data.csv",engine="python")

for name, df in [("country_wise_latest", country_latest), ("covid_19_clean_complete", daily_full),
                  ("day_wise", day_wise), ("full_grouped", full_grouped), ("worldometer_data", worldometer)]:
    print(f"{name:<28} shape={df.shape}")



daily_full["Province/State"] = daily_full["Province/State"].fillna("Not Reported")


name_fix = {
    "US": "USA",
    "Korea, South": "South Korea",
    "Congo (Kinshasa)": "Congo",
    "Congo (Brazzaville)": "Congo",
    "Czechia": "Czech Republic (Czechia)",
    "Taiwan*": "Taiwan",
}
for df in (country_latest, daily_full, full_grouped, day_wise):
    if "Country/Region" in df.columns:
        df["Country/Region"] = df["Country/Region"].replace(name_fix)
worldometer["Country/Region"] = worldometer["Country/Region"].replace(name_fix)


num_cols = worldometer.select_dtypes(include=np.number).columns
worldometer[num_cols] = worldometer[num_cols].fillna(0)
worldometer["WHO Region"] = worldometer["WHO Region"].fillna("Unknown")
worldometer["Continent"] = worldometer["Continent"].fillna("Unknown")


junk_rows = ["Diamond Princess", "MS Zaandam", "Channel Islands"]
worldometer = worldometer[~worldometer["Country/Region"].isin(junk_rows)]


assert daily_full.duplicated().sum() == 0, "Unexpected duplicate rows"
assert (day_wise["Confirmed"].diff().dropna() >= 0).all(), "Confirmed should never decrease"

print("Cleaning complete. Remaining nulls in worldometer:", worldometer.isnull().sum().sum())


latest = day_wise.iloc[-1]
latest_date = latest["Date"].strftime("%d %b %Y")

total_confirmed = int(latest["Confirmed"])
total_deaths = int(latest["Deaths"])
total_recovered = int(latest["Recovered"])
total_active = int(latest["Active"])
global_cfr = total_deaths / total_confirmed * 100
global_recovery_rate = total_recovered / total_confirmed * 100

print(f"=== GLOBAL SNAPSHOT as of {latest_date} ===")
print(f"Confirmed : {total_confirmed:,}")
print(f"Deaths    : {total_deaths:,}  (Case Fatality Rate: {global_cfr:.2f}%)")
print(f"Recovered : {total_recovered:,}  (Recovery rate: {global_recovery_rate:.2f}%)")
print(f"Active    : {total_active:,}")
print(f"Countries reporting: {int(latest['No. of countries'])}")


fig, ax = plt.subplots(figsize=(11, 6))
ax.plot(day_wise["Date"], day_wise["Confirmed"], label="Confirmed", linewidth=2.2)
ax.plot(day_wise["Date"], day_wise["Recovered"], label="Recovered", linewidth=2.2)
ax.plot(day_wise["Date"], day_wise["Deaths"], label="Deaths", linewidth=2.2)
ax.plot(day_wise["Date"], day_wise["Active"], label="Active", linewidth=2.2, linestyle="--")
ax.fill_between(day_wise["Date"], day_wise["Confirmed"], alpha=0.08)
ax.set_title("Global COVID-19 Cumulative Trend")
ax.set_xlabel("Date")
ax.set_ylabel("Number of cases")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(human_format))
ax.legend(frameon=True)
fig.autofmt_xdate()
plt.show()


day_wise["New cases 7d avg"] = day_wise["New cases"].rolling(7).mean()
day_wise["New deaths 7d avg"] = day_wise["New deaths"].rolling(7).mean()

fig, axes = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
axes[0].bar(day_wise["Date"], day_wise["New cases"], color="#4C72B0", alpha=0.35, label="Daily new cases")
axes[0].plot(day_wise["Date"], day_wise["New cases 7d avg"], color="#08306B", linewidth=2.4, label="7-day average")
axes[0].set_title("Daily New Confirmed Cases (Global)")
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(human_format))
axes[0].legend()

axes[1].bar(day_wise["Date"], day_wise["New deaths"], color="#C44E52", alpha=0.35, label="Daily new deaths")
axes[1].plot(day_wise["Date"], day_wise["New deaths 7d avg"], color="#67000D", linewidth=2.4, label="7-day average")
axes[1].set_title("Daily New Deaths (Global)")
axes[1].legend()
fig.autofmt_xdate()
fig.tight_layout()
plt.show()


top10_confirmed = country_latest.nlargest(10, "Confirmed").sort_values("Confirmed")
top10_deaths = country_latest.nlargest(10, "Deaths").sort_values("Deaths")

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
axes[0].barh(top10_confirmed["Country/Region"], top10_confirmed["Confirmed"], color=sns.color_palette("Blues_r", 10))
axes[0].set_title("Top 10 Countries by Confirmed Cases")
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(human_format))

axes[1].barh(top10_deaths["Country/Region"], top10_deaths["Deaths"], color=sns.color_palette("Reds_r", 10))
axes[1].set_title("Top 10 Countries by Deaths")
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(human_format))
fig.tight_layout()
plt.show()


significant = country_latest[country_latest["Confirmed"] >= 1000].copy()

top10_cfr = significant.nlargest(10, "Deaths / 100 Cases").sort_values("Deaths / 100 Cases")
top10_recovery = significant.nlargest(10, "Recovered / 100 Cases").sort_values("Recovered / 100 Cases")

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
axes[0].barh(top10_cfr["Country/Region"], top10_cfr["Deaths / 100 Cases"], color=sns.color_palette("OrRd", 10))
axes[0].set_title("Highest Case Fatality Rate\n(countries with ≥1,000 cases)")
axes[0].set_xlabel("Deaths per 100 cases (%)")

axes[1].barh(top10_recovery["Country/Region"], top10_recovery["Recovered / 100 Cases"], color=sns.color_palette("BuGn", 10))
axes[1].set_title("Highest Recovery Rate\n(countries with ≥1,000 cases)")
axes[1].set_xlabel("Recovered per 100 cases (%)")
fig.tight_layout()
plt.show()


continent_summary = worldometer[worldometer["Continent"] != "Unknown"].groupby(
    "Continent", as_index=False
)[["Population", "TotalCases", "TotalDeaths", "TotalTests"]].sum()

continent_summary["Cases per 1M"] = continent_summary["TotalCases"] / continent_summary["Population"] * 1e6
continent_summary["Deaths per 1M"] = continent_summary["TotalDeaths"] / continent_summary["Population"] * 1e6
continent_summary = continent_summary.sort_values("Cases per 1M", ascending=False)

fig, ax = plt.subplots(figsize=(11, 6))
x = np.arange(len(continent_summary))
width = 0.38
ax.bar(x - width / 2, continent_summary["Cases per 1M"], width, label="Cases per 1M population", color="#4C72B0")
ax.bar(x + width / 2, continent_summary["Deaths per 1M"], width, label="Deaths per 1M population", color="#C44E52")
ax.set_xticks(x)
ax.set_xticklabels(continent_summary["Continent"], rotation=20)
ax.set_title("Population-Adjusted Impact by Continent")
ax.set_ylabel("Per 1 Million Population")
ax.legend()
fig.tight_layout()
plt.show()