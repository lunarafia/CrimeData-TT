import pandas as pd
import numpy as np
import os

folder = r"E:\Programming\CrimeData-TT\Research_Sources\TTPS Crime Stats"

files = [
    "TTPS_Crime_Statistics_FY2018.csv",
    "TTPS_Crime_Statistics_FY2019.csv",
    "TTPS_Crime_Statistics_FY2020.csv",
    "TTPS_Crime_Statistics_FY2021.csv",
    "TTPS_Crime_Statistics_FY2022.csv",
    "TTPS_Crime_Statistics_FY2023.csv",
    "TTPS_Crime_Statistics_FY2024.csv",
    "TTPS_Crime_Statistics_FY2025.csv"
]

allYears = []
for file in files:
    file_path = os.path.join(folder, file)

    try:
        df = pd.read_csv(file_path) #read csv
        year = int(os.path.splitext(file)[0].rsplit("FY", 1)[1])
        df["year"] = year #adds a year column
        df["source_file"] = file
        allYears.append(df)
    except (FileNotFoundError, pd.errors.EmptyDataError) as e:
        print(f"Skipping file {file}: {e}")
    except Exception as e:
        print(f"Unexpected error with file {file}: {e}")

#combine all annual datasets
if allYears:
    crimeData = pd.concat(allYears, ignore_index=True)

    #export
    crimeData.to_csv(
        "TTPS_Crime_Statistics_2018_2025.csv",
        index=False
    )
else:
    print("No data files were loaded. Please check the file paths.")

