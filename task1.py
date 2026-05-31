import pandas as pd

df = pd.read_csv("dataset.csv")

df.columns = df.columns.str.lower().str.replace(" ", "_")

df["gender"] = df["gender"].str.lower().str.strip()

df.to_csv("cleaned_dataset.csv", index=False)

print("Cleaned dataset saved successfully!")