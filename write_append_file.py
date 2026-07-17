import pandas as pd

df = pd.DataFrame({
    "Name": ["John", "Alice"],
    "Salary": [50000, 60000]
})

df.to_csv("employees.csv")

#writing data in a exiting file

df.to_csv(
    "employees.csv",
    mode="a",
    header=False,
    index=False
)