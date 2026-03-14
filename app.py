from fastapi import FastAPI, HTTPException, status, Response, Form, Request
from pydantic import BaseModel
from itertools import islice
import uuid

class User(BaseModel):
    username:str
    password:str

app = FastAPI()

users = [
    User(username="user123", password="password123")
]

sessions = {}

@app.post("/login")
def login(response:Response, username:str=Form(), password:str=Form()):
    user = User(username=username, password=password)
    if user not in users:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")
    token = str(uuid.uuid4())
    sessions[token] = username
    response.set_cookie(key="session_token", value=token, httponly=True, secure=True)

@app.get("/user")
def get_user(req:Request):
    token = req.cookies.get("session_token")
    if not token or token not in sessions:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")

    username = sessions[token]
    user = next(i for i in users if i.username==username)
    return user
