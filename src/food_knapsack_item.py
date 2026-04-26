import math
from src.food import Food
from src.knapsack import KnapsackItem
from pydantic import BaseModel

class FoodKnapsackItem(KnapsackItem, BaseModel):
    food: Food
    value: int = 0
    weight: int = 0
    limit: int = -1
    
    def weighted_value(self):
        value = self.value * 40 + self.food.calories * 15 + \
            self.food.protein * 15 + self.food.carbs * 25 + self.food.fat * 5
        return math.floor(value)

    def weighted_weight(self):
        weight = self.weight * 0 + self.food.calories * 50 + \
            self.food.protein * 10 + self.food.carbs * 5 + self.food.fat * 35
        return math.floor(weight)
    
    def weighted_limit(self):
        return self.limit
    
    def __str__(self):
        return f"{self.value()}, {self.weight()}, {self.food}"