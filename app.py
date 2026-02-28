from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from typing import Annotated

from pydantic import BaseModel, constr, field_validator, Field

blacklist = "кринж", "рофл", "вайб"

class Feedback(BaseModel):
    name: str = Field(
        ...,
        min_length=2,
        max_length=50,
        description="Имя"
    )
    message: str = Field(
        ...,
        min_length=10,
        max_length=500,
        description="Отзыв"
    )

    @field_validator("message", mode="before")
    def message_validator(cls, v:str)->str:
        if any(black in v.lower() for black in blacklist):
            raise ValueError("Использование недопустимых слов")
        return v

app = FastAPI()

feedbacks = []

@app.post("/feedback")
def check_user(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}