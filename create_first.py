from fastapi import FastAPI

app = FastAPI()
#path parameter directly inside url
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id
    }
@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI"
    }


@app.get("/about")
def about():
    return {
        "name": "Aila",
        "course": "B.Tech CSE"
    }


@app.get("/hello")
def hello():
    return {
        "message": "Hello from FastAPI"
    }