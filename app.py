from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from pydantic import BaseModel

class Feedback(BaseModel):
    name:str
    message:str

app = FastAPI()

feedbacks = []

@app.post("/feedback")
def check_user(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}