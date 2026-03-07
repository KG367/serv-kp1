from fastapi import FastAPI

from typing import Optional

from pydantic import BaseModel, Field, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: Optional[int] = Field(None, gt=0)
    is_subscribed: Optional[bool]

app = FastAPI()

feedbacks = []

@app.post("/create_user")
def create_user(user: UserCreate):
    return user