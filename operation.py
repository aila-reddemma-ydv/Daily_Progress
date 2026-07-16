import pandas as pd
import numpy as np

data = {
    "Name": ["John", "Alice", "Bob", "David"],
    "Age": [25, 30, np.nan, 35],#NaN stands for Not a Number. In Pandas, it represents a missing or unavailable value.
    "Salary": [50000, np.nan, 55000, 70000]
}

df = pd.DataFrame(data)

print(df)

print(df.isnull())#check whether value is present or not
print(df.isnull().sum())#count of null values

print(df.notnull())#opposite of isnull
df.fillna(method="ffill")#forward fill copies previous value
df.fillna(method="bfill")#backward fill copies next value
df.dropna()#remove missing values

df.dropna(axis=1)#Remove Columns with Missing Values

df.fillna(0)#instead of removing replace with value

df["Age"].fillna(df["Age"].median())


df = pd.DataFrame({
    "Name": ["John", "Alice", "John"],
    "Age": [25, 30, 25]
})

print(df.duplicated())
print(df.duplicated().sum())
print(df.drop_duplicates())
print(df.dtypes)#check data type
print()










