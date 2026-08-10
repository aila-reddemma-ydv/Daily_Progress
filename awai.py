import asyncio

async def hello():
    print("Start")

    await asyncio.sleep(2)

    print("End")

asyncio.run(hello())

'''import requests
import json

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

# Convert HTTP response JSON into a Python dictionary
data = response.json()

# Store the dictionary in a JSON file
with open("response.json", "w") as file:
    json.dump(data, file, indent=4)

print("Response stored successfully!")

import numpy as np
import threading
import time
import asyncio
import json
import requests


# -------------------------------
# 1. Take restaurant/order input
# -------------------------------

n = int(input("Enter number of orders: "))

orders = []

for _ in range(n):

    d = {}

    d["name"] = input("Enter customer name: ")
    d["food"] = input("Enter food: ")
    d["location"] = input("Enter location: ")

    # Random price between 100 and 200
    d["price"] = np.random.randint(100, 201)

    orders.append(d)


# --------------------------------
# 2. Async food preparation task
# --------------------------------

async def task(order):

    print(f"{order['food']} Started")

    # Non-blocking wait
    await asyncio.sleep(2)

    print(f"{order['food']} Finished")


async def main():

    # Run all food tasks concurrently
    await asyncio.gather(
        *(task(order) for order in orders)
    )


# Start asyncio event loop
asyncio.run(main())


# --------------------------------
# 3. Payment using threading
# --------------------------------

def payment():
    print("Processing payment...")

    # Simulates payment processing
    time.sleep(4)

    print("Payment successfully completed")


# Create thread
payment_thread = threading.Thread(target=payment)

# Start thread
payment_thread.start()

# Wait for payment thread to finish
payment_thread.join()


# --------------------------------
# 4. API request
# --------------------------------

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

# Check whether request was successful
response.raise_for_status()

# Convert JSON response into Python dictionary
data = response.json()


# --------------------------------
# 5. Store API response in JSON
# --------------------------------

with open("response.json", "w") as file:

    json.dump(
        data,
        file,
        indent=4
    )

print("Response stored successfully!")