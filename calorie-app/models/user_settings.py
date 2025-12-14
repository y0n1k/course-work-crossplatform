# models/user_settings.py

class UserSettings:
    def __init__(self,
                 sex="Жіноча",      # "male" або "female"
                 age=25,
                 height_cm=170.0,
                 weight_kg=65.0,
                 goal="Схуднути"    # "lose", "maintain", "gain"
                 ):
        self.sex = sex
        self.age = age
        self.height_cm = height_cm
        self.weight_kg = weight_kg
        self.goal = goal
