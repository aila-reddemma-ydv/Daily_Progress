'''
import pandas as pd

pd.Series(data, index=None, dtype=None, name=None)'''

import pandas as pd

numbers = [10, 20, 30, 40]

s = pd.Series(numbers)

print(s)
print(s[2])
print(s[1:4])#only positive indexes
#if accessing usinh negative indexes

print(s.iloc[-1])#integer location
print(s.iloc[0:2])
import numpy as np

arr = np.array([100, 200, 300])

s1 = pd.Series(arr)

print(s1)

s2 = pd.Series(100, index=["A", "B", "C", "D"])

print(s2)

s3 = pd.Series([1, 2, 3], dtype="float")

print(s3)


s4 = pd.Series([10, 20, 30], name="Marks")

print(s4)

print(s.index)#Returns the index labels
print(s.values)#Returns the values as a NumPy array
print(s.dtype)#Returns the data type
print(s.shape)#Returns the shape
print(s.size)#Returns the number of elements
print(s.name)#Returns the Series name