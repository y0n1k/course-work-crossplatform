# utils/calculations.py

def calc_actual_value(per_100g: float, grams: float) -> float:
    return per_100g * grams / 100.0


def calc_bmr(sex: str, weight_kg: float, height_cm: float, age: int) -> float:
    s = (sex or "").strip().lower()

    # підтримка і для укр, і для варіантів male/female
    is_male = s in ("чоловіча", "чоловік", "male", "m")

    if is_male:
        return 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        return 10 * weight_kg + 6.25 * height_cm - 5 * age - 161


def calc_tdee(bmr: float, activity_factor: float = 1.2) -> float:
    return bmr * activity_factor


def calc_target_calories(sex: str,
                         weight_kg: float,
                         height_cm: float,
                         age: int,
                         goal: str,
                         activity_factor: float = 1.2) -> float:
    bmr = calc_bmr(sex, weight_kg, height_cm, age)
    tdee = calc_tdee(bmr, activity_factor)

    goal = goal.lower()
    if goal == "схуднути":
        return tdee * 0.8
    elif goal == "набрати":
        return tdee * 1.15
    else:  # "maintain"
        return tdee


def calc_macro_norms(weight_kg: float, calories_target: float) -> dict:
    if weight_kg <= 0 or calories_target <= 0:
        return {
            "protein": 60.0,
            "fat": 50.0,
            "carbs": 200.0,
            "fiber": 20.0,
        }

    protein = 1.6 * weight_kg
    fat = 0.8 * weight_kg

    used_calories = 4 * protein + 9 * fat
    remaining_calories = max(0.0, calories_target - used_calories)
    carbs = remaining_calories / 4.0 if remaining_calories > 0 else 0.0

    fiber = calories_target / 1000.0 * 14.0

    return {
        "protein": protein,
        "fat": fat,
        "carbs": carbs,
        "fiber": fiber,
    }
