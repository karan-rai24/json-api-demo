from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="JSON API Demo")


@app.get("/hello")
async def hello():
    return {"message": "Hello, World!"}


@app.get("/time")
async def get_time():
    return {"time": datetime.now().isoformat()}
