from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

@app.post("/calculate")
def add_ep(num1:int, num2:int):
    return {"result": num1 + num2}