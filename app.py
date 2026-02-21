import fastapi

app = fastapi.FastAPI()

@app.get("/")
def read_root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}