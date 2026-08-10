import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    user = response.json()

    print("Name :", user["name"])
    print("Email:", user["email"])
    print("City :", user["address"]["city"])

except requests.exceptions.RequestException as e:
    print("Error:", e)