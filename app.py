from fastapi import FastAPI, HTTPException, status, Response, Form, Request
from pydantic import BaseModel
import uuid
import secrets
import itsdangerous
import traceback

class User(BaseModel):
    username:str
    password:str
    user_id:uuid.UUID

app = FastAPI()

users = [
    User(username="user123", password="password123", user_id=uuid.uuid4())
]

SECRET = secrets.token_hex(16)
signer = itsdangerous.Signer(SECRET)

sessions = {}

@app.post("/login")
def login(response:Response, username:str=Form(), password:str=Form()):
    for user in users:
        if user.username==username and user.password==password:
            break
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")
    
    signature = signer.sign(str(user.user_id)).decode()
    print(signature)
    sessions[str(user.user_id)] = user
    print(str(user.user_id), signature)
    response.set_cookie(key="session_token", value=signature, httponly=True, max_age=3600)

@app.get("/profile")
def get_profile(req:Request):
    token = req.cookies.get("session_token")
    print(token)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")
    
    try:
        id = signer.unsign(token).decode()
        user:User = sessions[id]
        return {"username": user.username, "user_id": user.user_id}
    except:
        traceback.print_exc() # for debug
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")
