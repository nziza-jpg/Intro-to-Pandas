import pandas as pd

data = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", None, None, None],
    "Salary": [100, 200, None, None]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df, "\n")

print("First 2 rows:\n", df.head(2), "\n")
print("Last 2 rows:\n", df.tail(2), "\n")

print("Total null values:\n", df.isnull().sum(), "\n")

print("DataFrame info:\n", df.info(), "\n")

df_rows_dropped = df.dropna()
print("After dropping rows with nulls:\n", df_rows_dropped, "\n")

df_cols_dropped = df.dropna()
print("After dropping columns with nulls:\n", df_cols_dropped, "\n")

df_salary_filled = df.copy()
df_salary_filled["Salary"] = df_salary_filled["Salary"].fillna(300)
print("After filling Salary nulls with 300:\n ", df_salary_filled, "\n")

df_role_filled = df.copy()
df_role_filled["Role"] = df_role_filled["Role"].fillna("CEO")
print("After filling Role nulls with 'CEO':\n", df_role_filled, "\n")