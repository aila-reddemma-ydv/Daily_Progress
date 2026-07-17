import pandas as pd

df1 = pd.DataFrame({
    "Name": ["John", "Alice"],
    "Age": [25, 30]
})

df2 = pd.DataFrame({
    "Name": ["Bob", "David"],
    "Age": [28, 35]
})



'''What is concat()?

Concatenate means attach or combine DataFrames either:

Vertically (row-wise)default
Horizontally (column-wise)'''

#vertical
result = pd.concat([df1, df2])

print(result)
result2 = pd.concat(
    [df1, df2],
    ignore_index=True
)
print(result2)

#horizantal
result3=pd.concat(
    [df1, df2],
    axis=1
)
print(result3)

#merging

employees = pd.DataFrame({
    "Emp_ID": [101,102,103],
    "Name": ["John","Alice","Bob"],
    "Dept_ID": [1,2,1]
})

departments = pd.DataFrame({
    "Dept_ID": [1,2],
    "Department": ["IT","HR"]
})

result = pd.merge(
    employees,
    departments,
    on="Dept_ID"
)

print(result)

#1.inner join
m1=pd.merge(employees, departments, on="Dept_ID", how="inner")
print(m1)

#2.left join
m2=pd.merge(employees, departments, on="Dept_ID", how="left")
print(m2)

#3.right join
m3=pd.merge(
    employees,
    departments,
    how="right"
)
print(m3)

#4.outer join
m4=pd.merge(
    employees,
    departments,
    how="outer"
)
print(m4)

#joining
'''#joining
print(df1.join(df2))'''
import pandas as pd

employees = pd.DataFrame({
    "Name": ["John", "Alice", "Bob"],
    "Salary": [50000, 60000, 55000]
})

print(employees)
departments = pd.DataFrame({
    "Department": ["IT", "HR", "Finance"]
})

print(departments)

print(employees.join(departments))

employees = pd.DataFrame({
    "Name": ["John", "Alice", "Bob"]
}, index=[1,2,3])

departments = pd.DataFrame({
    "Department": ["IT","HR"]
}, index=[1,2])

print(employees.join(
    departments,
    how="left"
))

print(employees.join(
    departments,
    how="inner"
))

employees = pd.DataFrame({
    "Dept_ID":[1,2,1],
    "Name":["John","Alice","Bob"]
})

departments = pd.DataFrame({
    "Department":["IT","HR"]
}, index=[1,2])

print(employees.join(departments,on="Dept_ID"))