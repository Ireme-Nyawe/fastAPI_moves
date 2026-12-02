from http.client import HTTPException
from typing import List
from uuid import uuid4

from fastapi import FastAPI
from models import User, Gender, Role

app = FastAPI()

db: List[User] = [
    User(id=uuid4(), 
    first_name="jean",
    last_name="mukiza",
    gender=Gender.male,
    middle_name="karekezi",
    roles=[Role.student]
    ),
    User(id=uuid4(),
    first_name="john",
    last_name="doe",
    gender=Gender.male,
    roles=[Role.user],
    middle_name="karekezi"
    )  
    ]
@app.get("/")
async def root():
    return {"message": "Hello, World!"}

@app.get("/api/v1/users")
async def get_users():
    return db ;

@app.post("/api/v1/users")
async def create_user(user: User):
    db.append(user)
    return user

@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id: str):
    for user in db:
        if str(user.id) == user_id:
            db.remove(user)
            return {"message": "User deleted successfully"}
    raise HTTPException(status_code=404, detail={f"User with ID {user_id} not found"})