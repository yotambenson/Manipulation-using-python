import pandas as pd
import numpy as np


data = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", np.nan, np.nan, np.nan],
    "Salary": [100, 200, np.nan, np.nan]
}


df = pd.DataFrame(data)
print("--- Initial DataFrame ---")
print(df)


print("\n--- Initial 2 values ---")
print(df.head(2))
print("\n--- Last 2 values ---")
print(df.tail(2))


print("\n--- Total number of null values ---")
print(df.isnull().sum().sum())


print("\n--- Detailed information ---")
df.info()


df_rows_dropped = df.dropna()
print("\n--- DataFrame after dropping rows with nulls ---")
print(df_rows_dropped)


df_cols_dropped = df.dropna(axis=1)
print("\n--- DataFrame after dropping columns with nulls ---")
print(df_cols_dropped)


df['Salary'] = df['Salary'].fillna(300)
print("\n--- DataFrame after filling Salary nulls with 300 ---")
print(df)


df['Role'] = df['Role'].fillna('CEO')
print("\n--- Final DataFrame (Role nulls filled with 'CEO') ---")
print(df)
