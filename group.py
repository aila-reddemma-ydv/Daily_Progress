import pandas as pd

data = {
    "Name": ["John", "Alice", "Bob", "David", "Emma", "James"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT"],
    "Salary": [50000, 60000, 55000, 70000, 45000, 65000],
    "Age": [25, 30, 28, 35, 22, 32]
}

df = pd.DataFrame(data)

print(df)
print(df.groupby("Department"))
print(df.groupby("Department")["Salary"].mean())
print(df.groupby("Department")["Salary"].sum())
print(df["Age"].max())
print(df.groupby("Department")["Name"].count())
print(df.groupby("Department")["Salary"].min())
print(df.groupby("Department")["Salary"].max())

#Instead of running several commands separately, use agg().
print(df.groupby("Department")["Salary"].agg(
    ["count", "sum", "mean", "min", "max"]
))

print(df.groupby(["Department", "Gender"])["Salary"].mean())

print(df.groupby("Department").agg({
    "Salary": ["mean", "max"],
    "Age": ["min", "max"]
}))





