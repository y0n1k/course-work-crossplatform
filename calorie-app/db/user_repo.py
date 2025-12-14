from db.database import get_connection
from models.user_settings import UserSettings

def load_user_settings() -> UserSettings:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT sex, age, height_cm, weight_kg, goal FROM user_profile WHERE id=1;")
        row = cur.fetchone()
        if not row:
            return UserSettings()  # дефолт
        return UserSettings(
            sex=row["sex"],
            age=row["age"],
            height_cm=row["height_cm"],
            weight_kg=row["weight_kg"],
            goal=row["goal"]
        )

def save_user_settings(settings: UserSettings):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO user_profile (id, sex, age, height_cm, weight_kg, goal)
            VALUES (1, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                sex=excluded.sex,
                age=excluded.age,
                height_cm=excluded.height_cm,
                weight_kg=excluded.weight_kg,
                goal=excluded.goal;
        """, (settings.sex, settings.age, settings.height_cm, settings.weight_kg, settings.goal))
        conn.commit()
