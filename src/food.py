from operator import add
from functools import reduce
import copy
from pydantic import BaseModel, field_validator

class Food(BaseModel):
    code: str
    name: str
    photo_url: str
    calories: float = 0.0
    fat: float = 0.0
    carbs: float = 0.0
    protein: float = 0.0

    @field_validator('calories', 'fat', 'carbs', 'protein')
    @classmethod
    def round_values(cls, v):
        return round(v, 2)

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
    def reduce(food_list: list["Food"]) -> "Food":
        return reduce(add, food_list)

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
    
    def __repr__(self):
        return self.__str__()

    def __str__(self):
        lines = []
        for key in self.__dict__:
            value = getattr(self, key)
            if isinstance(value, str):
                if key == 'name':
                    lines.insert(0, f"{self.name}:")
            else:
                lines.append(f"\n\t{key.capitalize()}: {round(value, 3)}")
        return "".join(lines)

    def zero(self):
        return Food.from_basic(self.name + " (Zero)")

    def __add__(self, other):
        buff = copy.copy(self)
        for key in buff.__dict__:
            value = getattr(buff, key)
            if not isinstance(value, str):
                value += getattr(other, key)
                setattr(buff, key, value)
        return buff
    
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
