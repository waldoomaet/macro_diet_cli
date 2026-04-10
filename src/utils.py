from pyexcel_ods import save_data
from collections import OrderedDict
from src.food import Food


def export(diet: list[tuple], all_food: list[Food], output: str = "output.ods"):
    book = OrderedDict()

    sheet = []
    sheet.append(["name", "weight (g)", "calories (Kcal)", "protein (g)", "carbs (g)", "fat (g)"])
    acc = Food("Total")
    total_weight = 0
    for name, amount in diet:
        for find in filter(lambda x: x.name == name, all_food):
            find = find * amount
            total_weight += amount * 100
            acc += find
            sheet.append([name, round(amount * 100, 2), find.calories, find.protein, find.carbs, find.fat])
    sheet.append([acc.name, f"{round(total_weight / 1000, 2)} Kg", acc.calories, acc.protein, acc.carbs, acc.fat])

    book.update({"diet": sheet})
    save_data(output, book)
