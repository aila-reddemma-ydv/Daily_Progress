from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# 1. Create Spark Session
spark = SparkSession.builder \
    .appName("EmployeeETL") \
    .master("local[*]") \
    .getOrCreate()

# 2. Read CSV
df = spark.read.csv(
    "file:///home/rgukt/Bridgelabz/syllabus/pyspark/employees.csv",
    header=True,
    inferSchema=True
)

print("Original Data:")
df.show()

df.write \
    .mode("overwrite") \
    .partitionBy("department") \
    .parquet("output/employees_partitioned")
    
# 3. Filter
filtered_df = df.filter(col("salary") > 50000)

# 4. Create new column
transformed_df = filtered_df.withColumn(
    "annual_salary",
    col("salary") * 12
)

print("Transformed Data:")
transformed_df.show()

# 5. Write as Parquet
transformed_df.write \
    .mode("overwrite") \
    .parquet("output/employees_parquet")

# 6. Read Parquet
parquet_df = spark.read.parquet(
    "output/employees_parquet"
)

print("Data read from Parquet:")
parquet_df.show()

spark.stop()