import duckdb
from src.food import Food


def get_food_by_name(name: str, country: str = "Sweden") -> list[Food]:
    with duckdb.connect("food.db") as conn:
        q = f"select code, product_name, image_url, \"energy-kcal_100g\", fat_100g, carbohydrates_100g, proteins_100g from open_food_facts where lower(product_name) like ? and lower(countries_en) like ? and \"energy-kcal_100g\" is not null and fat_100g is not null and carbohydrates_100g is not null and proteins_100g is not null"
        result = conn.execute(
            q, ('%'+name.lower()+'%', '%'+country.lower()+'%')).fetchall()
        return [Food(
            code=i[0],
            name=i[1],
            photo_url=i[2] if i[2] else '',
            calories=i[3],
            fat=i[4],
            carbs=i[5],
            protein=i[6]
        ) for i in result]


def get_food_by_code(codes: list[str]) -> list[Food]:
    with duckdb.connect("food.db") as conn:
        q = f"select code, product_name, image_url, \"energy-kcal_100g\", fat_100g, carbohydrates_100g, proteins_100g from open_food_facts where {' or '.join(['code = ?' for _ in range(len(codes))])} and \"energy-kcal_100g\" is not null and fat_100g is not null and carbohydrates_100g is not null and proteins_100g is not null"
        result = conn.execute(q, codes).fetchall()
        return [Food(
            code=i[0],
            name=i[1],
            photo_url=i[2] if i[2] else '',
            calories=i[3],
            fat=i[4],
            carbs=i[5],
            protein=i[6]
        ) for i in result]
