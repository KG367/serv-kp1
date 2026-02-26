from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from pydantic import BaseModel

class User(BaseModel):
    name:str
    age:int

app = FastAPI()

def is_adult(age:int):
    return age>=18

@app.post("/user")
def check_user(user: User):
    return dict(user, is_adult=is_adult(user.age))