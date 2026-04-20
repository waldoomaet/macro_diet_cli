import duckdb


def search_food(name: str, country: str = "Sweden") -> list:
    with duckdb.connect("food.db") as conn:
        q = f"select code, image_url, product_name, \"energy-kcal_100g\", proteins_100g, carbohydrates_100g, fat_100g, brands from open_food_facts where lower(product_name) like ? and lower(countries_en) like ?"
        result = conn.execute(
            q, ('%'+name.lower()+'%', '%'+country.lower()+'%')).fetchall()
        return [{
            "id": i[0],
            "photo": i[1],
            "name": i[2],
            "calories": i[3],
            "protein": i[4],
            "carbs": i[5],
            "fat": i[6]
        } for i in result]


def get_food_by_code(code: str) -> list:
    with duckdb.connect("food.db") as conn:
        q = f"select code, image_url, product_name, \"energy-kcal_100g\", proteins_100g, carbohydrates_100g, fat_100g from open_food_facts where code = ?"
        result = conn.execute(q, (code, )).fetchone()
        return {
            "id": result[0],
            "photo": result[1],
            "name": result[2],
            "calories": result[3],
            "protein": result[4],
            "carbs": result[5],
            "fat": result[6]
        }
