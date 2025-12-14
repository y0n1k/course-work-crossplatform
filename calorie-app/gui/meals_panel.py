import tkinter as tk
from tkinter import ttk
from typing import List, Dict, Callable


class MealsByTypePanel(tk.Frame):
    def __init__(self,
                 master,
                 on_delete_meal: Callable[[int], None],
                 **kwargs):
        super().__init__(master, **kwargs)
        self.on_delete_meal = on_delete_meal

        # Щоб панель могла розширюватись
        self.columnconfigure(0, weight=1)

    def update_meals(self, meals: List[Dict]):
        """Оновлює відображення прийомів їжі по типах."""
        # Спочатку очищаємо все
        for child in self.winfo_children():
            child.destroy()

        if not meals:
            ttk.Label(self, text="Ще не додано прийом їжі").grid(row=0, column=0, sticky="w")
            return

        # Групуємо по типу прийому їжі
        grouped: Dict[str, List[Dict]] = {}
        for m in meals:
            grouped.setdefault(m["meal_type"], []).append(m)

        # Хочемо фіксований порядок блоків
        meal_order = ["Сніданок", "Перекус", "Обід", "Вечеря"]

        row_idx = 0
        for meal_type in meal_order:
            if meal_type not in grouped:
                continue

            items = grouped[meal_type]
            total_cal = sum(m["calories"] for m in items)

            # Блок для одного типу прийому їжі
            lf = ttk.LabelFrame(self, text=f"{meal_type} – {total_cal:.0f} ккал")
            lf.grid(row=row_idx, column=0, sticky="ew", pady=5)
            lf.columnconfigure(0, weight=1)

            # Страви всередині блоку
            inner_row = 0
            for m in items:
                # Текст страви: назва, грами, калорії
                txt = f"{m['product_name']} – {m['grams']:.0f} г – {m['calories']:.1f} ккал"

                lbl = ttk.Label(lf, text=txt)
                lbl.grid(row=inner_row, column=0, sticky="w", padx=5, pady=2)

                btn = ttk.Button(
                    lf,
                    text="Видалити",
                    command=lambda mid=m["id"]: self.on_delete_meal(mid)
                )
                btn.grid(row=inner_row, column=1, sticky="e", padx=5, pady=2)

                inner_row += 1

            row_idx += 1
