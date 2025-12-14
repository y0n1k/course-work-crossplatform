# gui/user_profile_panel.py

import tkinter as tk
from tkinter import ttk
from typing import Callable
from models.user_settings import UserSettings


class UserProfilePanel(tk.Frame):
    def __init__(self,
                 master,
                 on_settings_changed: Callable[[UserSettings], None],
                 initial_settings: UserSettings,
                 **kwargs):
        super().__init__(master, **kwargs)
        self.on_settings_changed = on_settings_changed

        # Локальні змінні
        self.var_sex = tk.StringVar(value=initial_settings.sex)
        self.var_age = tk.StringVar(value=str(initial_settings.age))
        self.var_height = tk.StringVar(value=str(initial_settings.height_cm))
        self.var_weight = tk.StringVar(value=str(initial_settings.weight_kg))
        self.var_goal = tk.StringVar(value=initial_settings.goal)

        # Розмітка
        row = 0
        ttk.Label(self, text="Стать:").grid(row=row, column=0, sticky="e")
        self.cmb_sex = ttk.Combobox(
            self,
            textvariable=self.var_sex,
            values=["Чоловіча", "Жіноча"],
            state="readonly",
            width=10
        )
        self.cmb_sex.grid(row=row, column=1, sticky="w", padx=(5, 15))

        ttk.Label(self, text="Вік:").grid(row=row, column=2, sticky="e")
        self.entry_age = ttk.Entry(self, textvariable=self.var_age, width=6)
        self.entry_age.grid(row=row, column=3, sticky="w", padx=(5, 15))

        row += 1
        ttk.Label(self, text="Зріст (см):").grid(row=row, column=0, sticky="e")
        self.entry_height = ttk.Entry(self, textvariable=self.var_height, width=6)
        self.entry_height.grid(row=row, column=1, sticky="w", padx=(5, 15))

        ttk.Label(self, text="Вага (кг):").grid(row=row, column=2, sticky="e")
        self.entry_weight = ttk.Entry(self, textvariable=self.var_weight, width=6)
        self.entry_weight.grid(row=row, column=3, sticky="w", padx=(5, 15))

        row += 1
        ttk.Label(self, text="Ціль:").grid(row=row, column=0, sticky="e")
        self.cmb_goal = ttk.Combobox(
            self,
            textvariable=self.var_goal,
            values=["Схуднути", "Підтримувати", "Набрати"],
            state="readonly",
            width=10
        )
        self.cmb_goal.grid(row=row, column=1, sticky="w", padx=(5, 15))

        self.btn_apply = ttk.Button(self, text="Затсосувати", command=self._apply)
        self.btn_apply.grid(row=row, column=3, sticky="e")

        # Трохи відступів
        for c in range(4):
            self.columnconfigure(c, weight=0)

    def _apply(self):
        # Спробуємо зчитати значення та створити UserSettings
        try:
            age = int(self.var_age.get())
            height = float(self.var_height.get())
            weight = float(self.var_weight.get())
        except ValueError:
            tk.messagebox.showwarning("Помилка введення.",
                                      "Вік має бути цілим числом. Вага і зріст мають бути числами.")
            return

        if age <= 0 or height <= 0 or weight <= 0:
            tk.messagebox.showwarning(
                "Некоректні значення",
                "Вік, зріст та вага мають бути додатніми числами."
            )
            return

        sex = self.var_sex.get()
        goal = self.var_goal.get()

        settings = UserSettings(
            sex=sex,
            age=age,
            height_cm=height,
            weight_kg=weight,
            goal=goal
        )
        self.on_settings_changed(settings)
