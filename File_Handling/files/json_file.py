import json

data = {
    "id": 101,
    "name": "Reema",
    "salary": 50000
}

with open("employee.json", "w") as file:
    json.dump(data, file,)
with open("employee.json", "r") as file:
    data=json.load(file)
print(data)
