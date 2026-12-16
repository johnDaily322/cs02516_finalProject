# Adam Eichen
# 12-15-26
# Final Project
# Metadata Row and Column counter

### IMPORTED PACKAGES ###

from pathlib import Path
import pandas as pd

### COUNT ROWS AND COLUMNS ##

folder = Path("/mnt/c/Users/eiche/Documents/rowan/courses/cs02516_bigDataToolsTechniques/final/final_project/datasets")
#folder = Path(r"C:\Users\eiche\Documents\rowan\courses\cs02516_bigDataToolsTechniques\final\final_project\datasets")

total_rows = 0
for f in sorted(folder.glob("*.csv.gz")):
    print(f)
    cols = len(pd.read_csv(f, nrows=0).columns)
    rows = sum(len(chunk) for chunk in pd.read_csv(f, usecols=[0], chunksize=50_000))
    total_rows += rows
    print(f"{f.name}: {rows:,} rows x {cols} columns")

print(f"\nTotal rows across all files: {total_rows:,}")
