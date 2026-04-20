import math
from src.food import Food
from src.knapsack import KnapsackItem

class FoodKnapsackItem(KnapsackItem):
    def __init__(self, food: Food, arbitrary_value: int = 0, arbitrary_weight: int = 0, limit: int = 0):
        self.food = food
        self.__value = arbitrary_value
        self.__weight = arbitrary_weight
        self.limit = limit

    def value(self):
        value = self.__value * 0.5 + self.food.calories * 0.15 + \
            self.food.protein * 0.15 + self.food.carbs * 0.1 + self.food.fat * 0.1
        return math.floor(value)

    def weight(self):
        weight = self.__weight * 0 + self.food.calories * 0.5 + \
            self.food.protein * 0.1 + self.food.carbs * 0.2 + self.food.fat * 0.2
        return math.floor(weight)
    def __repr__(self):
            return f"{self.__value}, {self.__weight}, {self.food}"