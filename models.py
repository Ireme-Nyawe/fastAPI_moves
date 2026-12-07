from enum import Enum
from typing import List, Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Gender(str, Enum):
    male = "male"
    female = "female"


class Role(str,Enum):
    admin = "admin"
    user = "user"
    student = "student"


class User(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    middle_name: Optional[str] = Field(default=None, max_length=100)
    gender: Gender
    roles: List[Role] = Field(min_length=1)


class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    middle_name: Optional[str] = Field(default=None, max_length=100)
    gender: Optional[Gender] = None
    roles: Optional[List[Role]] = None