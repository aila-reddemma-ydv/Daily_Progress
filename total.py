# ============================================================
# FASTAPI COMPLETE PRACTICE FILE
# ============================================================

# ------------------------------------------------------------
# 1. IMPORTS
# ------------------------------------------------------------

from fastapi import FastAPI, Header, Request, Response
from pydantic import BaseModel


# ------------------------------------------------------------
# 2. CREATE FASTAPI APPLICATION
# ------------------------------------------------------------

# FastAPI() creates the FastAPI application object.
#
# app is the variable that stores our FastAPI application.
#
# Uvicorn will later find this object using:
#
# uvicorn create_first:app --reload
#
# create_first -> create_first.py
# app          -> FastAPI object
# --reload     -> automatically restart when code changes

app = FastAPI()


# ------------------------------------------------------------
# 3. PYDANTIC MODEL
# ------------------------------------------------------------

# BaseModel comes from Pydantic.
#
# We inherit from BaseModel to create a data model.
#
# Pydantic automatically validates incoming data.

class User(BaseModel):

    # name must be a string
    name: str

    # age must be an integer
    age: int

    # email is optional
    # None means the value can be missing
    email: str | None = None


# ------------------------------------------------------------
# 4. TEMPORARY DATABASE
# ------------------------------------------------------------

# For now we are using a Python list as our database.
#
# Later we will replace this with MySQL/MongoDB/PostgreSQL.

users = [
    {
        "id": 1,
        "name": "Aila",
        "age": 21,
        "email": "aila@example.com"
    },
    {
        "id": 2,
        "name": "Ravi",
        "age": 22,
        "email": "ravi@example.com"
    }
]


# ============================================================
# 5. HOME ROUTE
# ============================================================

@app.get("/")
def home():

    # return sends data back to the client.
    #
    # FastAPI converts this Python dictionary
    # into a JSON response.

    return {
        "message": "Welcome to FastAPI"
    }


# ============================================================
# 6. GET ALL USERS
# ============================================================

@app.get("/users")
def get_users():

    # GET is generally used to READ data.

    return users


# ============================================================
# 7. GET ONE USER USING PATH PARAMETER
# ============================================================

@app.get("/users/{user_id}")
def get_user(user_id: int):

    # {user_id} is a PATH PARAMETER.
    #
    # Example:
    #
    # /users/10
    #
    # user_id = 10
    #
    # : int tells FastAPI that user_id
    # should be an integer.

    for user in users:

        if user["id"] == user_id:

            return user

    # User doesn't exist

    return {
        "message": "User not found"
    }


# ============================================================
# 8. QUERY PARAMETERS
# ============================================================

@app.get("/search")
def search_users(
    name: str | None = None,
    age: int | None = None
):

    # Query parameters come after ? in the URL.
    #
    # Example:
    #
    # /search?name=Aila&age=21
    #
    # name = "Aila"
    # age = 21

    return {
        "name": name,
        "age": age
    }


# ============================================================
# 9. QUERY PARAMETER WITH DEFAULT VALUE
# ============================================================

@app.get("/products")
def get_products(
    category: str | None = None,
    limit: int = 10
):

    # Example:
    #
    # /products?category=mobile&limit=5
    #
    # category = "mobile"
    # limit = 5
    #
    # If limit isn't supplied:
    # limit = 10

    return {
        "category": category,
        "limit": limit
    }


# ============================================================
# 10. POST - CREATE USER
# ============================================================

@app.post("/users", status_code=201)
def create_user(user: User):

    # POST is generally used to CREATE data.
    #
    # user: User means:
    #
    # Request body must follow the User Pydantic model.
    #
    # Example JSON:
    #
    # {
    #     "name": "Sita",
    #     "age": 23,
    #     "email": "sita@example.com"
    # }
    #
    # FastAPI receives JSON
    #          ↓
    # Pydantic validates it
    #          ↓
    # User object is created
    #          ↓
    # Function receives user

    new_user = {

        # Generate a simple ID
        "id": len(users) + 1,

        # Access Pydantic model values
        "name": user.name,
        "age": user.age,
        "email": user.email
    }

    # Add user to our temporary database

    users.append(new_user)

    # Return newly created user

    return new_user


# ============================================================
# 11. PUT - UPDATE COMPLETE USER
# ============================================================

@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    user: User
):

    # PUT is generally used to replace/update a resource.
    #
    # URL:
    #
    # /users/1
    #
    # Body:
    #
    # {
    #     "name": "Aila Updated",
    #     "age": 22,
    #     "email": "new@example.com"
    # }

    for existing_user in users:

        if existing_user["id"] == user_id:

            # Update all fields

            existing_user["name"] = user.name
            existing_user["age"] = user.age
            existing_user["email"] = user.email

            return existing_user

    return {
        "message": "User not found"
    }


# ============================================================
# 12. PATCH - PARTIAL UPDATE
# ============================================================

# PATCH is normally used when you want to update
# only part of a resource.
#
# For example:
#
# {
#     "age": 25
# }
#
# without sending name/email.
#
# We use a separate model where fields are optional.

class UserUpdate(BaseModel):

    name: str | None = None
    age: int | None = None
    email: str | None = None


@app.patch("/users/{user_id}")
def partial_update_user(
    user_id: int,
    user: UserUpdate
):

    for existing_user in users:

        if existing_user["id"] == user_id:

            # Only update values that were provided.

            if user.name is not None:
                existing_user["name"] = user.name

            if user.age is not None:
                existing_user["age"] = user.age

            if user.email is not None:
                existing_user["email"] = user.email

            return existing_user

    return {
        "message": "User not found"
    }


# ============================================================
# 13. DELETE USER
# ============================================================

@app.delete("/users/{user_id}")
def delete_user(user_id: int):

    # DELETE is used to remove a resource.

    for user in users:

        if user["id"] == user_id:

            users.remove(user)

            return {
                "message": "User deleted successfully"
            }

    return {
        "message": "User not found"
    }


# ============================================================
# 14. REQUEST OBJECT
# ============================================================

@app.get("/request-info")
def request_info(request: Request):

    # Request contains information about
    # the incoming HTTP request.

    return {

        # HTTP method
        "method": request.method,

        # Complete URL
        "url": str(request.url),

        # Request headers
        "headers": dict(request.headers)
    }


# ============================================================
# 15. READING A REQUEST HEADER
# ============================================================

@app.get("/headers")
def get_headers(
    user_agent: str | None = Header(default=None)
):

    # Header() tells FastAPI to get the value
    # from the HTTP request headers.
    #
    # Example header:
    #
    # User-Agent: Chrome

    return {
        "user_agent": user_agent
    }


# ============================================================
# 16. RESPONSE OBJECT
# ============================================================

@app.get("/custom-response")
def custom_response(response: Response):

    # Response lets us modify the HTTP response.

    response.headers["X-Custom-Header"] = "FastAPI"

    return {
        "message": "Custom response"
    }


# ============================================================
# 17. PATH + QUERY PARAMETER
# ============================================================

@app.get("/users/{user_id}/details")
def user_details(
    user_id: int,
    show_email: bool = False
):

    # Example:
    #
    # /users/10/details?show_email=true
    #
    # 10 -> Path parameter
    # true -> Query parameter

    return {
        "user_id": user_id,
        "show_email": show_email
    }


# ============================================================
# END OF FILE
# ============================================================