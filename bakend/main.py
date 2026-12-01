from fastapi import FastAPI
from weather import forcastget

app = FastAPI()

@app.get("/")
def home():
    return {"message": "weatherfit working my man"} 

@app.get("/weather")
def weather():
    return forcastget()
