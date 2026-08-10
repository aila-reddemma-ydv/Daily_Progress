# ============================================================
# COMPLETE FASTAPI PRACTICE PROJECT
# ============================================================

# ============================================================
# 1. IMPORTS
# ============================================================

from fastapi import (
    FastAPI,
    APIRouter,
    Request,
    Response,
    Header,
    HTTPException,
    status
)

from pydantic import BaseModel


# ============================================================
# 2. CREATE FASTAPI APPLICATION
# ============================================================

# FastAPI() creates the main application.

app = FastAPI(
    title="Complete FastAPI Practice API",
    description="Learning FastAPI from basic to CRUD",
    version="1.0.0"
)


# ============================================================
# 3. PYDANTIC MODELS
# ============================================================

# ------------------------------------------------------------
# User model
# ------------------------------------------------------------

class User(BaseModel):

    name: str
    age: int
    email: str


# ------------------------------------------------------------
# User update model
# ------------------------------------------------------------

# All fields are optional because PATCH
# updates only the fields provided by the client.

class UserUpdate(BaseModel):

    name: str | None = None
    age: int | None = None
    email: str | None = None


# ------------------------------------------------------------
# Product model
# ------------------------------------------------------------

class Product(BaseModel):

    name: str
    price: float
    category: str


# ------------------------------------------------------------
# Product update model
# ------------------------------------------------------------

class ProductUpdate(BaseModel):

    name: str | None = None
    price: float | None = None
    category: str | None = None


# ============================================================
# 4. TEMPORARY DATABASE
# ============================================================

# We are using Python lists as temporary databases.
#
# Later these will be replaced by MySQL/PostgreSQL/MongoDB.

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


products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "category": "Electronics"
    },
    {
        "id": 2,
        "name": "Phone",
        "price": 25000,
        "category": "Electronics"
    }
]


# ============================================================
# 5. HOME ROUTE
# ============================================================

@app.get("/")
def home():

    return {
        "message": "Welcome to FastAPI",
        "docs": "/docs"
    }


# ============================================================
# 6. REQUEST OBJECT
# ============================================================

@app.get("/request-info")
def request_info(request: Request):

    # Request object contains information about
    # the incoming HTTP request.

    return {
        "method": request.method,
        "url": str(request.url),
        "headers": dict(request.headers)
    }


# ============================================================
# 7. REQUEST HEADERS
# ============================================================

@app.get("/headers")
def get_headers(
    user_agent: str | None = Header(default=None)
):

    # Header() tells FastAPI to read
    # the value from HTTP request headers.

    return {
        "user_agent": user_agent
    }


# ============================================================
# 8. RESPONSE OBJECT
# ============================================================

@app.get("/custom-response")
def custom_response(response: Response):

    # We can modify the HTTP response.

    response.headers["X-Custom-Header"] = "FastAPI"

    return {
        "message": "Custom response"
    }


# ============================================================
# ============================================================
#                       USER ROUTER
# ============================================================
# ============================================================

# Create a router for user-related endpoints.

user_router = APIRouter()


# ============================================================
# USER - GET ALL
# ============================================================

@user_router.get("/")
def get_users():

    return users


# ============================================================
# USER - GET ONE
# ============================================================

@user_router.get("/{user_id}")
def get_user(user_id: int):

    # user_id is a PATH PARAMETER.

    for user in users:

        if user["id"] == user_id:

            return user

    # HTTPException is better than returning
    # a normal dictionary for an error.

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )


# ============================================================
# USER - SEARCH
# ============================================================

@user_router.get("/search/by-name")
def search_users(name: str):

    # name is a QUERY PARAMETER.
    #
    # Example:
    #
    # /users/search/by-name?name=Aila

    result = []

    for user in users:

        if user["name"].lower() == name.lower():

            result.append(user)

    return result


# ============================================================
# USER - CREATE
# ============================================================

@user_router.post(
    "/",
    status_code=status.HTTP_201_CREATED
)
def create_user(user: User):

    # user: User means:
    #
    # JSON request body
    #        ↓
    # Pydantic validation
    #        ↓
    # User object
    #
    # This is DESERIALIZATION.

    new_id = len(users) + 1

    new_user = {
        "id": new_id,
        "name": user.name,
        "age": user.age,
        "email": user.email
    }

    users.append(new_user)

    # Python dictionary
    #        ↓
    # JSON response
    #
    # This is SERIALIZATION.

    return new_user


# ============================================================
# USER - PUT
# ============================================================

@user_router.put("/{user_id}")
def update_user(
    user_id: int,
    user: User
):

    # PUT normally replaces/updates
    # the complete resource.

    for existing_user in users:

        if existing_user["id"] == user_id:

            existing_user["name"] = user.name
            existing_user["age"] = user.age
            existing_user["email"] = user.email

            return existing_user

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )


# ============================================================
# USER - PATCH
# ============================================================

@user_router.patch("/{user_id}")
def partial_update_user(
    user_id: int,
    user: UserUpdate
):

    # PATCH updates only the fields supplied.

    for existing_user in users:

        if existing_user["id"] == user_id:

            if user.name is not None:
                existing_user["name"] = user.name

            if user.age is not None:
                existing_user["age"] = user.age

            if user.email is not None:
                existing_user["email"] = user.email

            return existing_user

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )


# ============================================================
# USER - DELETE
# ============================================================

@user_router.delete("/{user_id}")
def delete_user(user_id: int):

    for user in users:

        if user["id"] == user_id:

            users.remove(user)

            return {
                "message": "User deleted successfully"
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )


# ============================================================
# ADD USER ROUTER TO MAIN APPLICATION
# ============================================================

# prefix="/users"
#
# means every route inside user_router
# automatically starts with /users.
#
# tags=["Users"]
#
# groups the endpoints under Users
# in Swagger documentation.

app.include_router(
    user_router,
    prefix="/users",
    tags=["Users"]
)


# ============================================================
# ============================================================
#                     PRODUCT ROUTER
# ============================================================
# ============================================================

product_router = APIRouter()


# ============================================================
# PRODUCT - GET ALL
# ============================================================

@product_router.get("/")
def get_products():

    return products


# ============================================================
# PRODUCT - GET ONE
# ============================================================

@product_router.get("/{product_id}")
def get_product(product_id: int):

    for product in products:

        if product["id"] == product_id:

            return product

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )


# ============================================================
# PRODUCT - SEARCH/FILTER
# ============================================================

@product_router.get("/search/filter")
def search_products(
    category: str | None = None,
    max_price: float | None = None
):

    # Example:
    #
    # /products/search/filter?category=Electronics
    #
    # OR
    #
    # /products/search/filter?max_price=30000
    #
    # OR both.

    result = products

    if category is not None:

        result = [
            product
            for product in result
            if product["category"].lower() == category.lower()
        ]

    if max_price is not None:

        result = [
            product
            for product in result
            if product["price"] <= max_price
        ]

    return result


# ============================================================
# PRODUCT - CREATE
# ============================================================

@product_router.post(
    "/",
    status_code=status.HTTP_201_CREATED
)
def create_product(product: Product):

    new_id = len(products) + 1

    new_product = {
        "id": new_id,
        "name": product.name,
        "price": product.price,
        "category": product.category
    }

    products.append(new_product)

    return new_product


# ============================================================
# PRODUCT - PUT
# ============================================================

@product_router.put("/{product_id}")
def update_product(
    product_id: int,
    product: Product
):

    for existing_product in products:

        if existing_product["id"] == product_id:

            existing_product["name"] = product.name
            existing_product["price"] = product.price
            existing_product["category"] = product.category

            return existing_product

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )


# ============================================================
# PRODUCT - PATCH
# ============================================================

@product_router.patch("/{product_id}")
def partial_update_product(
    product_id: int,
    product: ProductUpdate
):

    for existing_product in products:

        if existing_product["id"] == product_id:

            if product.name is not None:
                existing_product["name"] = product.name

            if product.price is not None:
                existing_product["price"] = product.price

            if product.category is not None:
                existing_product["category"] = product.category

            return existing_product

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )


# ============================================================
# PRODUCT - DELETE
# ============================================================

@product_router.delete("/{product_id}")
def delete_product(product_id: int):

    for product in products:

        if product["id"] == product_id:

            products.remove(product)

            return {
                "message": "Product deleted successfully"
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )


# ============================================================
# ADD PRODUCT ROUTER
# ============================================================

app.include_router(
    product_router,
    prefix="/products",
    tags=["Products"]
)


# ============================================================
# END OF FILE
# ============================================================