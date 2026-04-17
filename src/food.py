from functools import reduce
from operator import add
import copy

class Food:
    def __init__(self, name, calories=0.0, fat=0.0, carbs=0.0, protein=0.0):
        self.name: str = name
        self.calories: float = calories
        self.protein: float = protein
        self.carbs: float = carbs
        self.fat: float = fat

    def to_1g(self):
        for key in self.__dict__:
            value = getattr(self, key)
            if not isinstance(value, str):
                value /= 100
            setattr(self, key, value)

    def to_list(self) -> list:
        data = []
        for key in self.__dict__:
            value = getattr(self, key)
            data.append(value)
        return data

    @staticmethod
    def remove_zeros(food_list: list["Food"]):
        return list(filter(lambda x: "Zero" not in x.name, food_list))

    @staticmethod
    def sum(a) -> "Food":
        if not a:
            return Food("zero")
        return reduce(add, a)
    
    @staticmethod
    def reduce(food_list: list["Food"]):
        acc = {}
        for item in food_list:
            if item.name not in acc:
                acc[item.name] = item
            else:
                acc[item.name] += item
        return list(acc.values())
                

    def comp(self, other_obj: "Food"):
        for key in self.__dict__:
            value = getattr(self, key)
            if not isinstance(value, str):
                value = int(value)
                other = int(getattr(other_obj, key))
                print(f"{key}: ", end="")
                if value < other:
                    print(f"{value} < {other} (OO)")
                else:
                    print(f"{value} > {other} (XX)")

    def __mul__(self, other):
        buff = copy.copy(self)
        for key in buff.__dict__:
            value = getattr(buff, key)
            if not isinstance(value, str):
                value *= other
            setattr(buff, key, value)
        return buff

    def __sub__(self, other):
        buff = copy.copy(self)
        for key in buff.__dict__:
            value = getattr(buff, key)
            if not isinstance(value, str):
                value -= getattr(other, key)
                setattr(buff, key, value)
        return buff

    def __str__(self):
        lines = []
        for key in self.__dict__:
            value = getattr(self, key)
            if isinstance(value, str):
                lines.insert(0, f"{self.name}:")
            else:
                lines.append(f"\n\t{key.capitalize()}: {int(value)}")
        return "".join(lines)

    def zero(self):
        return Food(self.name + " (Zero)")

    def __add__(self, other):
        buff = copy.copy(self)
        for key in buff.__dict__:
            value = getattr(buff, key)
            if not isinstance(value, str):
                value += getattr(other, key)
                setattr(buff, key, value)
        return buff

    def __gt__(self, other):
        return all(
            getattr(self, key) > getattr(other, key)
            for key in self.__dict__
            if not isinstance(getattr(self, key), str)
        )

    def __lt__(self, other):
        return all(
            getattr(self, key) < getattr(other, key)
            for key in self.__dict__
            if not isinstance(getattr(self, key), str)
        )

    def __ge__(self, other):
        return all(
            getattr(self, key) >= getattr(other, key)
            for key in self.__dict__
            if not isinstance(getattr(self, key), str)
        )

    def __le__(self, other):
        return all(
            getattr(self, key) <= getattr(other, key)
            for key in self.__dict__
            if not isinstance(getattr(self, key), str)
        )

    def __eq__(self, other):
        return all(
            getattr(self, key) == getattr(other, key)
            for key in self.__dict__
            if not isinstance(getattr(self, key), str)
        )
