from dataclasses import dataclass
from datetime import datetime


@dataclass
class MealEntry:
    id: int
    product_id: int
    meal_type: str
    grams: float
    datetime: datetime
