import pandas as pd

data = [
    ["John", 25, 50000],
    ["Alice", 30, 60000],
    ["Bob", 28, 55000]
]

df = pd.DataFrame(
    data,
    columns=["Name", "Age", "Salary"]
)

print(df)

import numpy as np

arr = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

df1 = pd.DataFrame(
    arr,
    columns=["A", "B"]
)

print(df1)

import pandas as pd

data = {
    "Name": ["John", "Alice", "Bob"],
    "Age": [25, 30, 28]
}

df3 = pd.DataFrame(
    data,
    index=["E1", "E2", "E3"]
)

print(df3)