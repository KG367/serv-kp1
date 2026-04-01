from fastapi import FastAPI, HTTPException, status, Request, Header
from pydantic import BaseModel
import uuid
from typing import Annotated

app = FastAPI()

@app.get("/headers")
def get_headers(req: Request, user_agent:Annotated[str|None, Header()]=None, accept_language:Annotated[str|None, Header()]=None):
    if user_agent is None or accept_language is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="UUUU")
    return {"User-Agent": user_agent, "Accept-Language": accept_language}