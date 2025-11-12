import pandas as pd

# Load the dataset
df = pd.read_csv('data/Homininos_DataSet.csv')

# Print basic info
print("Shape:", df.shape)
print("\nData types:")
print(df.dtypes)
print("\nFirst 5 rows:")
print(df.head())
print("\nSummary statistics:")
print(df.describe())
print("\nMissing values:")
print(df.isnull().sum())
