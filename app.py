from fastapi import FastAPI, HTTPException, status, Response, Form, Request
from pydantic import BaseModel
import uuid
import secrets
import itsdangerous
import traceback
from datetime import datetime, timezone, timedelta

class User(BaseModel):
    username:str
    password:str
    user_id:uuid.UUID

app = FastAPI()

users = [
    User(username="user123", password="password123", user_id=uuid.uuid4())
]

SECRET = secrets.token_hex(16)
signer = itsdangerous.TimestampSigner(SECRET)

sessions = {}

@app.post("/login")
def login(response:Response, username:str=Form(), password:str=Form()):
    for user in users:
        if user.username==username and user.password==password:
            break
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")
    
    signature = signer.sign(str(user.user_id)).decode()
    sessions[str(user.user_id)] = user
    response.set_cookie(key="session_token", value=signature, httponly=True, max_age=3600)

@app.get("/profile")
def get_profile(req:Request, res:Response):
    token = req.cookies.get("session_token")
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")
    
    try:
        id, time = signer.unsign(token, 300, return_timestamp=True)
        id = id.decode()
        user:User = sessions[id]
        if datetime.now(timezone.utc)-time>=timedelta(minutes=3):
            signature = signer.sign(str(user.user_id)).decode()
            sessions[str(user.user_id)] = user
            res.set_cookie(key="session_token", value=signature, httponly=True, max_age=3600)
        return {"username": user.username, "user_id": user.user_id}
    except itsdangerous.SignatureExpired:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Session Expired")
    except:
        traceback.print_exc() # for debug
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unathorized")
