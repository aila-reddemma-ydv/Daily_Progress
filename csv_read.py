import pandas as pd

df = pd.read_csv("employees.csv")

print(df)


print(df.shape)
print(df.size)
print(df.columns)
print(df.index)
print(df.dtypes)
print(df.values)

print(df.head(2))#return first 2 rows
print(df.tail(3))#return last n rows
print(df.sample(2))#return random n rows
print(df.info())#Provides a concise summary of the DataFrame.
print(df.describe())#Generates descriptive statistics for numeric columns.
print(df.loc[1:3])#unlike python last index also included
print(df.loc[1:3, ["Name", "Salary"]])
print(df.iloc[1:4, 1:4])#last index is exclude

#Boolean indexing filters rows based on a condition.
print(df[df["Age"] > 25])
print(df[df["Salary"] > 55000])
print(df[
    (df["Department"] == "IT") &
    (df["Salary"] > 55000)
])
print(df[
    (df["Department"] == "HR") |
    (df["Salary"] > 65000)
])


print(
    df[df["Age"] > 25][["Name", "Salary"]]
)

#adding columns
df["Department"] = ["IT", "HR", "Finance", "IT"]

print(df)

df.loc[1, "Salary"] = 65000

print(df)

df.rename(
    columns={"Salary": "MonthlySalary"},
    inplace=True
)

df.drop(columns=["Age"], inplace=True)#3. What does inplace=True do?

#It modifies the original DataFrame directly instead of returning a new DataFrame


