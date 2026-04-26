from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Query
from pydantic import BaseModel
from src.food_knapsack_item import FoodKnapsackItem
from src.knapsack import Knapsack
from src.food import Food
import src.food_db as db


class KnapsackInput(BaseModel):
    class BaseGoal(BaseModel):
        calories: float
        protein: float
        carbs: float
        fat: float
    items: dict[str, FoodKnapsackItem]
    diet: BaseGoal


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/food/search/by_name")
def get_by_name(name: str, country: str = "Sweden"):
    return db.get_food_by_name(name, country)


@app.get("/food/search/by_code")
def get_by_code(code: list[str] = Query(...)):
    return db.get_food_by_code(code)


@app.post("/knapsack/iterative")
def calculate(knapsackInput: KnapsackInput):
    items = list(knapsackInput.items.values())
    for item in items:
        item.food *= 0.01

    diet_to_food = knapsackInput.diet.model_dump()
    diet_to_food['code'] = ''
    diet_to_food['name'] = ''
    diet_to_food['photo_url'] = ''
    goal = FoodKnapsackItem(food=Food(**diet_to_food))

    ks = Knapsack(items, goal.weighted_weight())
    result = ks.iterative_with_limit()
    return {items[k].food.name: v for k, v in result.counter().items()}
