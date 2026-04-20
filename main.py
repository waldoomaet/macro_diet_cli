from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import src.food_db as db

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/food/search/")
def read_item(name: str, country: str = "Sweden"):
    return db.search_food(name, country)