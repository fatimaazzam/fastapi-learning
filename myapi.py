from fastapi import FastAPI, HTTPException, status, Path
from typing import  Optional
from pydantic import BaseModel



app = FastAPI()

# Endpoint (URL)

@app.get("/")
def root():
    return {"message": "Welcome to the introduction to FastAPI"}

users = {
    1: { "name": "Ana", 
    "age": 23,
    "role": "developer",
    "website": "https://zerotoknowing.com"},

    2: { "name": "Fatima", 
    "age": 24,
    "role": "data scientist",
    "website": "https://zerotoknowing.com"},

    3: { "name": "Sara", 
    "age": 25,
    "role": "data scientist",
    "website": "https://zerotoknowing.com"},

    4: { "name": "Ali", 
    "age": 26,
    "role": "data scientist",
    "website": "https://zerotoknowing.com"},
}

# base Pydantic Model
class User(BaseModel):
    name: str
    age: int
    role: str
    website: str

class UpdateUser(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    role: Optional[str] = None
    website: Optional[str] = None


# Get Users
# www.zerotoknowing.com/users/{user_id}
@app.get("/users/{user_id}")
def get_user(user_id: int = Path(..., description="The ID of the user to retrieve", gt=0, lt=100)):
    if user_id not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return users[user_id]


# Create a user
@app.post("/users/{user_id}", status_code= status.HTTP_201_CREATED)
def create_user(user_id: int, user: User):
    if user_id in users:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    users[user_id] = user.dict()
    return user

# Update a user
@app.put("/users/{user_id}")
def update_user(user_id: int, user: UpdateUser):
    if user_id not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    current_user_data = users[user_id]

    if user.name is not None:
        current_user_data["name"] = user.name
    if user.age is not None:
        current_user_data["age"] = user.age
    if user.role is not None:
        current_user_data["role"] = user.role
    if user.website is not None:
        current_user_data["website"] = user.website
    return current_user_data


@app.delete("/users/{user_id}")
def delete_user(user_id: int = Path(..., description="The ID of the user to delete", gt=0, lt=100)):
    if user_id not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    deleted_user = users.pop(user_id)
    return {"message": "User deleted successfully" ,"deleted_user": deleted_user}


# Search for a user
@app.get("/users/search/")
def search_user(name: Optional[str] = None):
    if not name:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Name is required")
    for user in users.values():
        if user["name"].lower() == name.lower():
            return user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")