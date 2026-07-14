import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Shreesh Poojary\Shree Code\Projects\Data Analytics\mymoviedb (2).csv", engine='python', on_bad_lines = 'skip')

missing_values = df.isnull().sum()
print("--Missing Values--\n",missing_values[missing_values > 0],"\n\n")

df = df.dropna(subset=["Title"])
df['Overview'] = df['Overview'].fillna('No overview available.')
df['Popularity'] = df['Popularity'].fillna(0)
df['Vote_Count'] = df['Vote_Count'].fillna(0)
df['Vote_Average'] = df['Vote_Average'].fillna(0)
df['Original_Language'] = df['Original_Language'].fillna('Unknown')
df['Genre'] = df['Genre'].fillna('Unknown')
df["Poster_Url"] = df["Poster_Url"].fillna("NOT_Found")

df["Release_Date"] = pd.to_datetime(df["Release_Date"], errors='coerce')
df["Release_Year"] = df["Release_Date"].dt.year

missing_values = df.isnull().sum()
print("--Missing Values After Cleaning--\n",missing_values[missing_values > 0],"\n\n")

df["Genre"] = df["Genre"].str.capitalize()
df["Original_Language"] = df["Original_Language"].str.capitalize()

print("--Unique Values--\n")
for col in df.columns:
    print(f"{col} : {df[col].nunique()} Unique Values")

top_10 = df.sort_values("Popularity",ascending=False).head(10)
dfx = pd.DataFrame(top_10[["Title","Popularity"]])
plt.figure(figsize=(12,6))
dfx.groupby("Title")["Popularity"].sum().plot(kind="bar", color="skyblue",edgecolor='black',xlabel="Title",ylabel="Popularity",title="Top 10 Movies")
plt.grid(linestyle='--',linewidth=0.5)
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()


language_count = df["Original_Language"].value_counts().head(5)
plt.figure(figsize=(8,6))
plt.pie(language_count,labels=language_count.index,autopct="%1.f%%",startangle=90)
plt.legend()
plt.tight_layout()
plt.show()


plt.figure(figsize=(8,6))
df["Vote_Average"].plot(kind="hist",bins=15,color="pink",edgecolor="black",title="Distribution of Ratings")
plt.xlabel("Ratings")
plt.ylabel("Number of Ratings")
plt.legend()
plt.tight_layout()
plt.show()


valid_years = df[df["Release_Year"] > 0]
release_count = valid_years["Release_Year"].value_counts().sort_index()
df["Release_Date"] = df["Release_Date"].astype(str)
df["Release_Date"] = pd.to_datetime(df["Release_Date"])
df["Release_Year"] = df["Release_Date"].dt.year
release_count = df["Release_Year"].value_counts().sort_index()
plt.figure(figsize=(8,6))
plt.scatter(release_count.index,release_count.values,color='cornflowerblue',edgecolors='black',marker='o')
plt.title("Release Year VS Number of Shows")
plt.xlabel("Release Year")
plt.ylabel("Number of Shows")
plt.tight_layout()
plt.show()


contents = df.groupby(["Release_Year","Genre"]).size().unstack().fillna(0)
figs , axes = plt.subplots(3,2,figsize=(16,10))

axes[0,0].plot(contents.index,contents["Action"],color="red")
axes[0,0].set_title("Action Movies")
axes[0,0].set_xlabel(" Year")
axes[0,0].set_ylabel("Number of Shows")

axes[0,1].plot(contents.index,contents["Adventure"],color="green")
axes[0,1].set_title(" Adventure Movies")
axes[0,1].set_xlabel(" Year")
axes[0,1].set_ylabel("Number of Shows")

axes[1,0].plot(contents.index,contents["Animation"],color="skyblue")
axes[1,0].set_title("Animation Movies")
axes[1,0].set_xlabel(" Year")
axes[1,0].set_ylabel("Number of Shows")

axes[1,1].plot(contents.index,contents["Thriller"],color="black")
axes[1,1].set_title("Thriller Movies")
axes[1,1].set_xlabel(" Year")
axes[1,1].set_ylabel("Number of Shows")

axes[2,0].plot(contents.index,contents["Fantasy"],color="pink")
axes[2,0].set_title("Fantasy Movies")
axes[2,0].set_xlabel(" Year")
axes[2,0].set_ylabel("Number of Shows")

figs.suptitle("Comparision of Types of Movies")
plt.tight_layout()
plt.show()