from pathlib import Path
import pandas as pd
import shutil
import kagglehub

project = Path("..")
data_folder = project / "data"
output_folder = project / "outputs"


#making sure data folder exists 
data_folder.mkdir(parents =True, exist_ok=True)
output_folder.mkdir(parents=True, exist_ok=True )


#downloading data from kaggle
downloaded_dir = kagglehub.dataset_download("anandshaw2001/netflix-movies-and-tv-shows")
downloaded_file = Path(downloaded_dir) / "netflix_titles.csv"


# Like how many columns, rows does your dataset include
netflix_df = pd.read_csv(data_folder / "titles.csv")


#row_count
row_count = netflix_df.shape[0]
column_count = netflix_df.shape[1]
column_names = netflix_df.columns
missing_values = netflix_df.isna().sum()
column_names = netflix_df.columns


#Descriptive values
head_val = netflix_df.head()
tail_val = netflix_df.tail()
data_tp_df = netflix_df.dtypes
df_desc = netflix_df.describe()

#clean df to a csv file
netflix_df_clean = netflix_df.dropna()
output_file_path = output_folder / "clean_csv_output.csv"
netflix_df_clean.to_csv(output_file_path, index=False)

rev_output = output_folder / "inspection.txt"
print(
    f"---Dataframe---\n"
    f"Shape of the dataframe is {netflix_df.shape}\n"
    f"Number of rows is {row_count}\n"
    f"Number of columns is {column_count}\n"
    f"Number of columns is {column_names}\n"
    f"My Data types are {data_tp_df}\n"
    f"First five rows {head_val}\n"
    f"Last five rows {tail_val}\n"
    f"Numeric values for all Data {df_desc}\n"
    )






