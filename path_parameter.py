from fastapi import FastAPI, Header
from pydantic import BaseModel

app = FastAPI()


# =========================================
# Pydantic Model
# =========================================

class User(BaseModel):

    name: str
    age: int
    email: str | None = None


# =========================================
# Home
# =========================================

@app.get("/")
def home():

    return {
        "message": "Welcome to FastAPI"
    }


# =========================================
# Path Parameter
# =========================================

@app.get("/users/{user_id}")
def get_user(user_id: int):

    return {
        "user_id": user_id
    }


# =========================================
# Query Parameter
# =========================================

@app.get("/search")
def search_users(
    name: str | None = None,
    age: int | None = None
):

    return {
        "name": name,
        "age": age
    }


# =========================================
# Request Body
# =========================================

@app.post("/users", status_code=201)
def create_user(user: User):

    return {
        "message": "User created successfully",
        "user": user
    }


# =========================================
# Path + Body
# =========================================

@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    user: User
):

    return {
        "message": "User updated",
        "user_id": user_id,
        "user": user
    }


# =========================================
# Headers
# =========================================

@app.get("/headers")
def get_headers(
    user_agent: str | None = Header(default=None)
):

    return {
        "user_agent": user_agent
    }