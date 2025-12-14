from datetime import datetime, date
from typing import Dict, List, Optional
from db.database import get_connection
from utils.calculations import calc_actual_value



def add_meal(product_id: int, meal_type: str, grams: float, dt: Optional[datetime] = None):
    if dt is None:
        dt = datetime.now()

    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO meals (product_id, meal_type, grams, datetime)
            VALUES (?, ?, ?, ?);
            """,
            (product_id, meal_type, grams, dt.isoformat())
        )
        conn.commit()


def get_totals_for_date(day: date) -> Dict[str, float]:
    """Повертає сумарні калорії, білки, жири, вуглеводи, клітковину за день."""
    start = datetime.combine(day, datetime.min.time()).isoformat()
    end = datetime.combine(day, datetime.max.time()).isoformat()

    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT m.grams,
                   p.calories_per_100g,
                   p.protein_per_100g,
                   p.fat_per_100g,
                   p.carbs_per_100g,
                   p.fiber_per_100g
            FROM meals m
            JOIN products p ON p.id = m.product_id
            WHERE m.datetime BETWEEN ? AND ?;
            """,
            (start, end)
        )
        rows = cur.fetchall()

    totals = {
        "calories": 0.0,
        "protein": 0.0,
        "fat": 0.0,
        "carbs": 0.0,
        "fiber": 0.0,
    }

    for r in rows:
        grams = r["grams"]
        totals["calories"] += calc_actual_value(r["calories_per_100g"], grams)
        totals["protein"] += calc_actual_value(r["protein_per_100g"], grams)
        totals["fat"] += calc_actual_value(r["fat_per_100g"], grams)
        totals["carbs"] += calc_actual_value(r["carbs_per_100g"], grams)
        totals["fiber"] += calc_actual_value(r["fiber_per_100g"], grams)

    return totals

def get_meals_with_products_for_date(day: date) -> List[Dict]:
    """Повертає список прийомів їжі за день з назвами продуктів і калоріями."""
    start = datetime.combine(day, datetime.min.time()).isoformat()
    end = datetime.combine(day, datetime.max.time()).isoformat()

    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT 
                m.id AS meal_id,
                m.meal_type,
                m.grams,
                p.name AS product_name,
                p.calories_per_100g
            FROM meals m
            JOIN products p ON p.id = m.product_id
            WHERE m.datetime BETWEEN ? AND ?
            ORDER BY m.meal_type, m.id;
            """,
            (start, end)
        )
        rows = cur.fetchall()

    meals: List[Dict] = []
    for r in rows:
        grams = r["grams"]
        calories = calc_actual_value(r["calories_per_100g"], grams)
        meals.append({
            "id": r["meal_id"],
            "meal_type": r["meal_type"],
            "product_name": r["product_name"],
            "grams": grams,
            "calories": calories,
        })
    return meals

def delete_meal(meal_id: int):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM meals WHERE id = ?;", (meal_id,))
        conn.commit()
