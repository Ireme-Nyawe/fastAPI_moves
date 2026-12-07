from typing import List, Optional
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, Query, status

from models import Gender, Role, User, UserUpdate

app = FastAPI(title="FastAPI Users", version="1.0.0")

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


def find_user(user_id: UUID) -> User:
    for user in db:
        if user.id == user_id:
            return user
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User with ID {user_id} not found",
    )


@app.get("/")
async def root():
    return {"message": "Hello, World!"}


@app.get("/api/v1/users", response_model=List[User])
async def get_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    gender: Optional[Gender] = None,
    role: Optional[Role] = None,
):
    users = db

    if gender is not None:
        users = [user for user in users if user.gender == gender]
    if role is not None:
        users = [user for user in users if role in user.roles]

    return users[skip:skip + limit]


@app.get("/api/v1/users/{user_id}", response_model=User)
async def get_user(user_id: UUID):
    return find_user(user_id)


@app.post("/api/v1/users", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: User):
    db.append(user)
    return user


@app.delete("/api/v1/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: UUID):
    user = find_user(user_id)
    db.remove(user)


@app.put("/api/v1/users/{user_id}", response_model=User)
@app.patch("/api/v1/users/{user_id}", response_model=User)
async def update_user(user_id: UUID, updated_user: UserUpdate):
    user = find_user(user_id)
    update_data = updated_user.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(user, field, value)

    return user