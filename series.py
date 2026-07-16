import pandas as pd 

l=pd.Series((1,2,3,4))
print(l)

#custom indexes
age = pd.Series(
    [20,25,30],
    index=["A","B","C"]
)

print(age)
print(age["B"])

student = {
    "John":90,
    "Alice":95,
    "Bob":80
}

s = pd.Series(student)

print(s)
print(s.loc["John"])#location label based
#Dictionary keys become indexes.

#Dictionary values become data