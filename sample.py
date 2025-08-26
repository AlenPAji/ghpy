import pandas as pd
import numpy as np
import re

df = pd.read_csv("students_messy.csv")
print(len(df))
print(df.head())
print("Columns:", len(df.columns))

# df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
# print(df.loc[df["Age"]>5])

print("2 locccccc",df.loc[2])

df.drop_duplicates(inplace=True)

df=df.map(lambda x: x.strip() if isinstance(x, str) else x)



df.dropna(subset=["Name", "Age", "Phone"], inplace=True)
# df = df.applymap(lambda x: np.nan if isinstance(x, str) and x.strip() == '' else x)

# df["Age"].replace(25, 26, inplace=True)  
# replaces 25 with 26 in Age column
df["Name"] = df["Name"].str.title().str.replace(r'[^a-zA-Z ]', '', regex=True)

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
print(df.loc[(df["Age"] < 3) | (df["Age"] > 25), "Age"])

df["Gender"] = df["Gender"].str.lower().map({
    "male": "Male", "m": "Male", "boy": "Male",
    "female": "Female", "f": "Female", "girl": "Female"
})