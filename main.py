from operator import index
from operator import index
from typing import List
from uuid import UUID, uuid4

from fastapi import FastAPI,HTTPException
from models import User, Gender, Role,UserUpdate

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
    raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")

@app.put("/api/v1/users/{user_id}")
async def update_user(user_id: UUID, updated_user: UserUpdate):
    for user in db:
        if(user.id == user_id):
            if updated_user.first_name is not None:
                user.first_name = updated_user.first_name
            if updated_user.last_name is not None:
                user.last_name = updated_user.last_name
            if updated_user.middle_name is not None:
                user.middle_name = updated_user.middle_name
            if updated_user.gender is not None:
                user.gender = updated_user.gender
            if updated_user.roles is not None:
                user.roles = updated_user.roles
            return 

    raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")