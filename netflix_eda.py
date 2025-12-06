import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

sns.set(style="whitegrid")

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Create output folder
output_folder = "netflix_eda_output"
os.makedirs(output_folder, exist_ok=True)

print("Running Netflix / Media EDA...")

# =======================================
# 1. Content Count by Type
# =======================================
type_counts = df["type"].value_counts()

plt.figure(figsize=(6, 4))
sns.barplot(x=type_counts.index, y=type_counts.values)
plt.title("Content Count by Type")
plt.xlabel("Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(f"{output_folder}/type_counts.png")
plt.close()

# =======================================
# 2. Release Year Trend
# =======================================
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
year_counts = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
sns.lineplot(x=year_counts.index, y=year_counts.values)
plt.title("Content Release Trend")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig(f"{output_folder}/year_trend.png")
plt.close()

# =======================================
# 3. Top 10 Genres
# =======================================
df["genres"] = df["listed_in"].fillna("").apply(lambda x: [g.strip() for g in x.split(",")])
genre_df = df.explode("genres")
top_genres = genre_df["genres"].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title("Top 10 Genres")
plt.xlabel("Count")
plt.ylabel("Genre")
plt.tight_layout()
plt.savefig(f"{output_folder}/top_genres.png")
plt.close()

# =======================================
# 4. Content Growth by Type Over Time
# =======================================
plt.figure(figsize=(12, 6))
sns.countplot(data=df, x="release_year", hue="type")
plt.title("Content Growth Over Time by Type")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig(f"{output_folder}/growth_by_type.png")
plt.close()

# =======================================
# 5. Movie Runtime Distribution
# =======================================
df_movies = df[df["type"] == "Movie"].copy()
df_movies["duration_min"] = df_movies["duration"].str.replace(" min", "", regex=False)
df_movies["duration_min"] = pd.to_numeric(df_movies["duration_min"], errors="coerce")

plt.figure(figsize=(10, 5))
sns.histplot(df_movies["duration_min"].dropna(), bins=30, kde=True)
plt.title("Movie Runtime Distribution")
plt.xlabel("Duration (minutes)")
plt.tight_layout()
plt.savefig(f"{output_folder}/movie_runtime_dist.png")
plt.close()

# =======================================
# 6. Summary Report
# =======================================
summary = f"""
Netflix / Media Dataset EDA Summary
-----------------------------------

Total Titles: {len(df)}
Movies: {type_counts.get('Movie', 0)}
TV Shows: {type_counts.get('TV Show', 0)}

Top 10 Genres:
{top_genres.to_string()}

Top Release Years:
{year_counts.sort_values(ascending=False).head(10).to_string()}
"""

with open(f"{output_folder}/eda_summary.txt", "w") as f:
    f.write(summary)

print("EDA Completed!")
print(f"All plots and summary saved in: {output_folder}")
