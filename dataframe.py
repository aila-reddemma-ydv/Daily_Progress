import pandas as pd

df = pd.DataFrame({

    "Name":["John","Alice","Bob"],

    "Age":[25,30,28],

    "Salary":[50000,60000,55000]

})

print(df)

print(df["Name"])#return series

print(df[["Name","Salary"]])#accessing multiple columns and this return dataframe