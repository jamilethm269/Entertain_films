import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
import numpy as np


#analyzing our data and comparing
#compare ratings (TV-MA, PG-13, TV-G)
#seeing if netflix leans more heavily into adult - oriented content(TV-MA) for its tv shows compared to its movie selections

project = Path(__file__).resolve().parent.parent 
project = Path("Entertain_films")
data_folder = project / "data"
output_folder = project / "outputs"
figure_folder = project / "figures"


figure_folder.mkdir(parents=True, exist_ok=True)
# input_csv = output_folder / "clean_csv_output.csv"
 
input_csv = Path("C:/Users/Jay/OneDrive/Desktop/SJS/Entertain_films/outputs/clean_csv_output.csv")
netflix_df = pd.read_csv(input_csv)

target_ratings = ['TV-G', 'PG-13', 'TV-MA']
filtered_df = netflix_df[netflix_df['rating'].isin(target_ratings)].copy()

#scatter plot
# #separate data frames for Movies and TV Shows
# movie_data = filtered_df[filtered_df['type'] == 'Movie']
# tv_data = filtered_df[filtered_df['type'] == 'TV Show']

# # the numeric mappings for x-axis 
# ratings_order = ['TV-G', 'PG-13', 'TV-MA']
# rating_indices = {'TV-G': 0, 'PG-13': 1, 'TV-MA': 2}

# # --- MAKING SURE THESE ARE DEFINED BEFORE PLOTTING/ forgot to define ---
# movie_x = movie_data['rating'].map(rating_indices)
# tv_x = tv_data['rating'].map(rating_indices)

# # Generate vertical slots for each title row
# movie_y = range(len(movie_data))
# tv_y = range(len(tv_data))

# #Create the scatter
# plt.figure(figsize=(9, 6))

# # Plot all individual Movie records with random spacing
# plt.scatter(
#     movie_x + np.random.uniform(-0.15, 0.15, len(movie_data)), 
#     movie_y, 
#     color='crimson', 
#     s=8, 
#     alpha=0.4, 
#     label='Movie', 
#     zorder=3
# )

# # Plot all individual TV Show records with random spacing
# plt.scatter(
#     tv_x + np.random.uniform(-0.15, 0.15, len(tv_data)), 
#     tv_y, 
#     color='royalblue', 
#     s=8, 
#     alpha=0.4, 
#     label='TV Show', 
#     zorder=3
# )

# # Titles/descriptions
# plt.title("Scatter Comparison of Maturity ratings ", fontsize=14, pad=15)
# plt.xlabel("Rating Category", fontsize=12)
# plt.ylabel("Number of Titles", fontsize=12)
# plt.grid(axis='both', linestyle='--', alpha=0.5, zorder=1)
# plt.xticks(ticks=[0, 1, 2], labels=ratings_order, fontsize=12)

# #legend in the corner
# plt.legend(title="Content Type", loc='upper left')

# plt.tight_layout()
# plt.savefig(figure_folder / "ratings_scatter_plot.png")
# plt.show()

# # import os
# # print("\n--- DETECTED REAL IMAGE LOCATION ---")
# # print(os.path.abspath(figure_folder / "ratings_scatter_plot.png"))
# # print("------------------------------------\n")




#Bar
summary_df = (
    filtered_df.groupby(["type", "rating"]).size().unstack(fill_value=0)
)

# Ensure the ratings are sorted in your specific chronological order
ratings_order = ["TV-G", "PG-13", "TV-MA"]
summary_df = summary_df[ratings_order]

# 4. Set Up the Bar Plot Graph
x = np.arange(len(ratings_order))  # X-axis positions (0, 1, 2)
width = 0.35  # Width of each individual bar

fig, ax = plt.subplots(figsize=(9, 6))

# Plot Movies (Left bars)
rects1 = ax.bar(
    x - width / 2,
    summary_df.loc["Movie"],
    width,
    label="Movie",
    color="crimson",
    alpha=0.8,
    zorder=3,
)

# Plot TV Shows (Right bars)
rects2 = ax.bar(
    x + width / 2,
    summary_df.loc["TV Show"],
    width,
    label="TV Show",
    color="royalblue",
    alpha=0.8,
    zorder=3,
)

# 5. Customize Chart Visuals
ax.set_title(" Bar comparison of selected ratings", fontsize=14, pad=15)
ax.set_ylabel("Number of Titles", fontsize=12)
ax.set_xlabel("Rating Category", fontsize=12)
ax.set_xticks(x)
ax.set_xticklabels(ratings_order, fontsize=12)

# Add gridlines behind the bars
ax.grid(axis="y", linestyle="--", alpha=0.5, zorder=1)

# Add Legend
ax.legend(title="Content Type", loc="upper left")

# 6. Save and Show
plt.tight_layout()
plt.savefig(figure_folder / "ratings_bar_plot.png")
plt.show()


plt.figure(figsize=(12, 6))
colors = ["crimson", "royalblue", "gold"]

# Left Chart: Movies
plt.subplot(1, 2, 1)  # 1 row, 2 columns, position 1
plt.pie(
    summary_df.loc["Movie"],
    labels=ratings_order,
    autopct="%1.1f%%",
    startangle=140,
    colors=colors,
)
plt.title("Movie Ratings Distribution")

# Right Chart: TV Shows
plt.subplot(1, 2, 2)  # 1 row, 2 columns, position 2
plt.pie(
    summary_df.loc["TV Show"],
    labels=ratings_order,
    autopct="%1.1f%%",
    startangle=140,
    colors=colors,
)
plt.title("TV Show Ratings Distribution")

# 5. Save and Show
plt.tight_layout()
plt.savefig(figure_folder / "ratings_pie_charts.png")


