from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

import models

app = FastAPI()

user = models.User(name="Альберт Владленович", id=1)

@app.get("/users")
def get_users():
    return user