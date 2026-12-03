from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from weather import forcastget



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "weatherfit working my man"} 

@app.get("/weather")
def weather():
    return forcastget()
