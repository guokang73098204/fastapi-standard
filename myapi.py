from fastapi import FastAPI, HTTPException, status, Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

users = {
    1: {
        "name": "kang",
        "website": "www.abc.com",
        "age": 52,
        "role": "devloper"
    }
}

# Base Pydantic Models
class User(BaseModel):
    name: str
    website: str
    age: int
    role: str

class UpdateUser(BaseModel):
    name: Optional[str] = None
    website: Optional[str] = None
    age: Optional[int] = None
    role: Optional[str] = None


@app.get("/")
def root():
    return {"message": "welcome to your introduction to FastApi"}


# get users
# www.abc.com/users/1
@app.get("/users/{user_id}")
def get_user(user_id: int = Path(..., description="The ID you want to get", gt=0, lt=100)):
    if user_id not in users:
        return HTTPException(status_code=404, detail="user not found")
    return users[user_id]

# create a user
@app.post("/users/{user_id}", status_code=status.HTTP_201_CREATED)
def create_user(user_id: int, user: User):
    if user_id in users:
        raise HTTPException("status_code=400", detail="User alreday exists")
    
    users[user_id] = user.dict()
    return user

#update a user
@app.put("/users/{user_id}")
def update_user(user_id: int, user: UpdateUser):
    if user_id not in User:
        return HTTPException(status_code=404, detail="user not found")
    
    current_user = users[user_id]

    if user.name is not None:
        current_user["name"] = user.name

    if user.website is not None:
        current_user["website"] = user.website

    if user.age is not None:
        current_user["age"] = user.age

    if user.role is not None:
        current_user["role"] = user.role

    return current_user

#delete a user
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="user not found")
    deleted_user = users.pop(user_id)
    return {
        "message": "user has been deleted",
        "deleted_user": deleted_user
        }

# search for a user
@app.get("/users/search/")
def search_by_name(name: Optional[str]=None):
    if not name:
        return {"message": "name parameter is required"}
    
    for val in users.values():
        if val["name"] == name:
            return val

        
    raise HTTPException(status_code=404, detail="name not found")
    