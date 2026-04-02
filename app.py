from fastapi import FastAPI, Header, Response
from pydantic import BaseModel
from typing import Annotated
from datetime import datetime

app = FastAPI()

class CommonHeaders(BaseModel):
    user_agent: str
    accept_language: str

@app.get("/headers")
def get_headers(headers: Annotated[CommonHeaders, Header()]):
    return headers

@app.get("/info")
def get_info(headers: Annotated[CommonHeaders, Header()], res:Response):
    res.headers.append("X-Server-Time", datetime.now().strftime("%y-%m-%dT%H:%m:%S"))
    return {"headers": headers,
        "message": 
            "Добро пожаловать! Ваши заголовки успешно обработаны."
        }
