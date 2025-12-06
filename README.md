# Exploratory Data Analysis on Netflix Media Dataset

This project performs Exploratory Data Analysis (EDA) on the Netflix / Media dataset.
It generates visual summaries including content distribution, ratings analysis, release-year trends, and category-based insights.
All plots and summaries are automatically saved as PNG files.

## Features

- Analyze counts by content type (Movies vs TV Shows)
- Explore genre/category distribution
- Visualize release year trends
- Analyze ratings and duration
- Automatically save all plots
- Clean, readable analysis workflow
- Works with any Netflix-style dataset
- Easy to extend with additional charts

## How to Run
**Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn
```
## Run the script
```bash
python netflix_eda.py
```
## Project Structure
```
netflix-eda/
├── content_type_distribution.png
├── genre_distribution.png
├── release_year_trend.png
├── rating_distribution.png
├── eda_summary.txt
├── netflix_eda.py
└── README.md
```
## Outputs

- content_type_distribution.png — Movie vs TV Show count
- genre_distribution.png — Genre/Category distribution
- release_year_trend.png — Titles released over the years
- rating_distribution.png — Ratings analysis
- eda_summary.txt — Summary of insights
