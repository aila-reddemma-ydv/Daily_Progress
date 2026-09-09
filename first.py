from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    avg,
    max,
    sum,
    count,
    row_number
)
from pyspark.sql.window import Window

spark=SparkSession.builder \
    .appName("RDD & SQL") \
    .getOrCreate()

sc=spark.sparkContext

print("\n SPARK APPLICATION")


data = [
    "id,name,department,salary,city",
    "1,Aila,IT,60000,Bangalore",
    "2,Ravi,HR,45000,Chennai",
    "3,John,IT,75000,Hyderabad",
    "4,Sara,Finance,65000,Bangalore",
    "5,David,IT,55000,Chennai",
    "6,Anu,HR,50000,Hyderabad",
    "7,Robert,Finance,80000,Bangalore",
    "8,Meena,IT,70000,Chennai",
    "9,Arun,Finance,60000,Hyderabad",
    "10,Divya,HR,48000,Bangalore"
]

rdd=sc.parallelize(data)
#rdd=sc.textfile("/employees.csv")
print(rdd.collect())
print(rdd.getNumPartitions())


partitions = rdd.glom().collect()
'''glom() is an RDD transformation that takes the elements inside each partition and puts them into a list.'''
for i, partition in enumerate(partitions):
    print(f"\nPartition {i}:")
    for record in partition:
        print(record)

rdd2 = rdd.map(
    lambda x: x.upper()
)

print("Transformation created")

print(rdd2.collect())

it = rdd.filter(
    lambda x: "IT" in x
)

print(it.collect())

header = rdd.first()

employees = rdd.filter(
    lambda x: x != header
)

print("Employee count:", employees.count())

it_names = employees \
    .filter(lambda x: x.split(",")[2] == "IT") \
    .map(lambda x: x.split(",")[1])

print(it_names.collect())

result = employees \
    .filter(lambda x: x.split(",")[2] == "IT") \
    .map(lambda x: (
        x.split(",")[1],
        int(x.split(",")[3])
    ))

print(result.collect())

dept_salary = employees.map(
    lambda x: (
        x.split(",")[2],
        int(x.split(",")[3])
    )
)

print(dept_salary.collect())

total_salary = dept_salary.reduceByKey(
    lambda a, b: a + b
)

print(total_salary.collect())

grouped = dept_salary.groupByKey()

result = grouped.map(
    lambda x: (x[0], list(x[1]))
)

print(result.collect())

sorted_dept = dept_salary.sortByKey()

print(sorted_dept.collect())

departments = employees.map(
    lambda x: x.split(",")[2]
).distinct()

print(departments.collect())

sample = employees.sample(
    withReplacement=False,
    fraction=0.3
)

print(sample.collect())

print(employees.take(5))



