import pandas as pd

# Read CSV file
df = pd.read_csv("data/SampleSuperstore.csv")

print(df.head())

df.info()

print(df.isnull().sum())

df = df.drop_duplicates()

df.to_csv("data/clean_superstore.csv", index=False)

print("Data cleaned successfully!")