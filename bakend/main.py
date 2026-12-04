from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .weather import forcastget
from .ai import getai

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:3000",
        "http://localhost:3000"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "WeatherFit working"}

@app.get("/weather")
def weather():
    data = forcastget()
    ai_response = getai(data)

    return {
        "weather": data,
        "ai": ai_response
    }