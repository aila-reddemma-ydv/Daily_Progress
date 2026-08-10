"""
=========================================================
Python Requests Library - Complete Example
=========================================================

This file demonstrates:

1. GET Request
2. Query Parameters
3. Custom Headers
4. POST Request with JSON
5. PUT Request
6. PATCH Request
7. DELETE Request
8. Reading Status Code
9. Reading Response Headers
10. Reading Response Body
11. Reading JSON
12. Cookies
13. Timeout
14. Error Handling
15. raise_for_status()

Public API Used:
https://jsonplaceholder.typicode.com
"""

import requests


# =========================================================
# Base URL
# =========================================================

# Base URL is stored in a variable so it can be reused.
# If the server changes, you only update it in one place.
BASE_URL = "https://jsonplaceholder.typicode.com"


# =========================================================
# 1. SIMPLE GET REQUEST
# =========================================================

print("\n========== GET REQUEST ==========\n")

try:

    # Sends an HTTP GET request to retrieve data.
    response = requests.get(f"{BASE_URL}/posts/1")

    # HTTP Status Code (200,404,500...)
    print("Status Code:", response.status_code)

    # Returns True if status code is between 200-399
    print("Request Successful:", response.ok)

    # Complete URL after redirects or query parameters
    print("URL:", response.url)

    # Returns all response headers
    print("\nHeaders:")
    print(response.headers)

    # Access a single header
    print("\nContent-Type:")
    print(response.headers["Content-Type"])

    # Returns response as plain string
    print("\nText:")
    print(response.text)

    # Returns raw bytes
    print("\nBytes:")
    print(response.content)

    # Converts JSON into Python Dictionary automatically
    data = response.json()

    print("\nJSON Dictionary:")
    print(data)

    # Access dictionary values
    print("\nPost Title:")
    print(data["title"])

except Exception as e:
    print(e)


# =========================================================
# 2. QUERY PARAMETERS
# =========================================================

print("\n========== QUERY PARAMETERS ==========\n")

# Instead of manually writing:
# ?userId=1

params = {
    "userId": 1
}

response = requests.get(
    f"{BASE_URL}/posts",
    params=params
)

# Python automatically creates:
# /posts?userId=1

print("Generated URL:")
print(response.url)

print("Number of Posts:")
print(len(response.json()))


# =========================================================
# 3. CUSTOM HEADERS
# =========================================================

print("\n========== CUSTOM HEADERS ==========\n")

headers = {

    # Tells server what response format we want
    "Accept": "application/json",

    # Used for authentication
    "Authorization": "Bearer MY_SECRET_TOKEN",

    # Identifies client application
    "User-Agent": "Python Requests Tutorial"
}

response = requests.get(
    f"{BASE_URL}/posts/1",
    headers=headers
)

print("Status:", response.status_code)


# =========================================================
# 4. POST REQUEST
# =========================================================

print("\n========== POST REQUEST ==========\n")

new_post = {

    "title": "Python Requests",

    "body": "Learning Requests Library",

    "userId": 101
}

# json= automatically:
# 1. Converts dictionary to JSON
# 2. Adds Content-Type: application/json

response = requests.post(
    f"{BASE_URL}/posts",
    json=new_post
)

print(response.status_code)
print(response.json())


# =========================================================
# 5. PUT REQUEST
# =========================================================

print("\n========== PUT REQUEST ==========\n")

updated_post = {

    "id": 1,

    "title": "Updated Title",

    "body": "Updated Body",

    "userId": 1
}

# PUT generally replaces the complete resource.

response = requests.put(
    f"{BASE_URL}/posts/1",
    json=updated_post
)

print(response.status_code)
print(response.json())


# =========================================================
# 6. PATCH REQUEST
# =========================================================

print("\n========== PATCH REQUEST ==========\n")

patch_data = {

    "title": "Only Title Changed"

}

# PATCH updates only provided fields.

response = requests.patch(
    f"{BASE_URL}/posts/1",
    json=patch_data
)

print(response.status_code)
print(response.json())


# =========================================================
# 7. DELETE REQUEST
# =========================================================

print("\n========== DELETE REQUEST ==========\n")

response = requests.delete(
    f"{BASE_URL}/posts/1"
)

print("Status:", response.status_code)


# =========================================================
# 8. COOKIES
# =========================================================

print("\n========== COOKIES ==========\n")

response = requests.get(BASE_URL)

# Cookies sent by server

print(response.cookies)


# =========================================================
# 9. TIMEOUT
# =========================================================

print("\n========== TIMEOUT ==========\n")

try:

    # Wait maximum 5 seconds.

    response = requests.get(
        f"{BASE_URL}/posts",
        timeout=5
    )

    print("Request Completed")

except requests.exceptions.Timeout:

    print("Server took too long.")


# =========================================================
# 10. ERROR HANDLING
# =========================================================

print("\n========== ERROR HANDLING ==========\n")

try:

    response = requests.get(
        f"{BASE_URL}/invalid_url"
    )

    # Raises exception automatically
    # if status code is 400 or 500 series.

    response.raise_for_status()

except requests.exceptions.HTTPError as e:

    print("HTTP Error")

    print(e)

except requests.exceptions.ConnectionError:

    print("Connection Error")

except requests.exceptions.Timeout:

    print("Timeout")

except requests.exceptions.RequestException as e:

    print("Some Request Error")

    print(e)


# =========================================================
# 11. DOWNLOAD IMAGE
# =========================================================

print("\n========== DOWNLOAD FILE ==========\n")

image_url = "https://picsum.photos/200"

response = requests.get(image_url)

# wb = Write Binary
# Used for images, videos, pdfs, zip files.

with open("image.jpg", "wb") as file:

    file.write(response.content)

print("Image Downloaded Successfully")


# =========================================================
# 12. FILE UPLOAD
# =========================================================

print("\n========== FILE UPLOAD ==========\n")

"""
Example only.

files = {
    "file": open("image.jpg", "rb")
}

response = requests.post(
    "https://example.com/upload",
    files=files
)

print(response.status_code)
"""


# =========================================================
# SUMMARY
# =========================================================

print("\n========== SUMMARY ==========\n")

print("""
requests.get()       -> Read Data

requests.post()      -> Create Data

requests.put()       -> Replace Data

requests.patch()     -> Update Partial Data

requests.delete()    -> Delete Data

params=              -> Query Parameters

headers=             -> HTTP Headers

json=                -> Send JSON

data=                -> Send Form Data

files=               -> Upload Files

timeout=             -> Maximum Waiting Time

response.status_code -> HTTP Status Code

response.headers     -> Response Headers

response.text        -> String Response

response.content     -> Bytes Response

response.json()      -> Dictionary

response.ok          -> True/False

response.cookies     -> Cookies

raise_for_status()   -> Raises exception for 4xx/5xx
""")