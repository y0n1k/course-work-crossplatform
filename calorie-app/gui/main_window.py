import tkinter as tk
from tkinter import ttk
from datetime import date
from typing import Optional

from db.meals_repo import (
    add_meal,
    get_totals_for_date,
    get_meals_with_products_for_date,
    delete_meal,
)
from .scroll import ScrollableFrame
from .user_profile import UserProfilePanel
from models.user_settings import UserSettings
from db.products_repo import search_products
from models.product import Product

from .meal_input_panel import MealInputPanel
from .meals_panel import MealsByTypePanel
from .search_panel import SearchPanel
from .summary_panel import SummaryPanel
from utils.calculations import calc_target_calories, calc_macro_norms
from db.user_repo import load_user_settings, save_user_settings


class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calorie Counter")
        self.root.geometry("750x625")

        # Стан
        self.selected_product: Optional[Product] = None
        self.user_settings = load_user_settings()
        self.current_target_calories: Optional[float] = None
        self.current_macro_norms = None

        # ---- ГОЛОВНИЙ ЛЕЙАУТ: 2 колонки ----
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)

        container = ttk.Frame(self.root)
        container.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)  # left
        container.columnconfigure(1, weight=1)  # right

        self.left_frame = ttk.Frame(container)
        self.left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        self.right_frame = ttk.Frame(container)
        self.right_frame.grid(row=0, column=1, sticky="nsew")

        # ---- ЛІВА КОЛОНКА: UserProfile -> Search -> MealInput -> Summary ----
        self.left_frame.columnconfigure(0, weight=0)

        # Row weights:
        # 0: profile (fixed)
        # 1: search (expand)
        # 2: meal input (fixed)
        # 3: summary (fixed)
        self.left_frame.rowconfigure(0, weight=0)
        self.left_frame.rowconfigure(1, weight=0)
        self.left_frame.rowconfigure(2, weight=0)
        self.left_frame.rowconfigure(3, weight=0)

        # 0) User profile panel (ввід параметрів)
        # Якщо у твоєму UserProfilePanel інший параметр callback — зміни тут.
        self.user_panel = UserProfilePanel(
            master=self.left_frame,
            initial_settings=self.user_settings,
            on_settings_changed=self.on_user_settings_changed
        )
        self.user_panel.grid(row=0, column=0, sticky="ew")

        # 1) Пошук/список продуктів
        self.search_panel = SearchPanel(
            master=self.left_frame,
            on_search=self.on_search,
            on_select_product=self.on_select_product
        )
        self.search_panel.grid(row=1, column=0, sticky="ew", pady=(10, 25))

        # 2) Вибрана страва + грами + meal type + Add
        self.meal_panel = MealInputPanel(
            master=self.left_frame,
            on_add_meal=self.on_add_meal
        )
        self.meal_panel.grid(row=2, column=0, sticky="ew", pady=(0, 25))

        # 3) Summary
        self.summary_panel = SummaryPanel(master=self.left_frame)
        self.summary_panel.grid(row=3, column=0, sticky="ew")

        # ---- ПРАВА КОЛОНКА: Meals blocks (scrollable) ----
        self.right_frame.columnconfigure(0, weight=1)
        self.right_frame.rowconfigure(0, weight=1)

        self.scroll_frame = ScrollableFrame(self.right_frame)
        self.scroll_frame.grid(row=0, column=0, sticky="nsew")

        self.scroll_frame.scrollable_frame.columnconfigure(0, weight=1)

        self.meals_panel = MealsByTypePanel(
            master=self.scroll_frame.scrollable_frame,
            on_delete_meal=self.on_delete_meal
        )
        self.meals_panel.grid(row=0, column=0, sticky="nsew")

        # ---- Початкові дані ----
        self.recalc_target_calories()
        self.refresh_totals()
        self.on_search("")  # показати всі продукти на старті

    def run(self):
        self.root.mainloop()

    def on_search(self, query: str):
        products = search_products(query)
        self.search_panel.update_results(products)

    def on_select_product(self, product: Optional[Product]):
        self.selected_product = product
        self.meal_panel.set_selected_product(product.name if product else "")

    def on_add_meal(self, grams: float, meal_type: str):
        if self.selected_product is None:
            tk.messagebox.showwarning("Не обрано продукт", "Будь ласка, оберіть продукт.")
            return

        if grams <= 0:
            tk.messagebox.showwarning("Неправильна вага", "Вага має бути більше 0")
            return

        try:
            add_meal(self.selected_product.id, meal_type, grams)
        except Exception as e:
            # щоб у консолі не губилось:
            print("Error while adding meal:", repr(e))
            tk.messagebox.showerror(
                "Помилка",
                "Виникла помилка під час збереження прийому їжі. Спробуйте ще раз"
            )
            return
        self.refresh_totals()

    def refresh_totals(self):
        totals = get_totals_for_date(date.today())
        self.summary_panel.update_totals(
            totals,
            getattr(self, "current_target_calories", None),
            getattr(self, "current_macro_norms", None),
        )
        self.refresh_meals_panel()

    def recalc_target_calories(self):
        # Рахуємо цільові калорії
        self.current_target_calories = calc_target_calories(
            sex=self.user_settings.sex,
            weight_kg=self.user_settings.weight_kg,
            height_cm=self.user_settings.height_cm,
            age=self.user_settings.age,
            goal=self.user_settings.goal
        )

        # І одразу рахуємо норми БЖВК/клітковини
        self.current_macro_norms = calc_macro_norms(
            weight_kg=self.user_settings.weight_kg,
            calories_target=self.current_target_calories
        )

    def on_user_settings_changed(self, new_settings: UserSettings):
        self.user_settings = new_settings
        save_user_settings(new_settings)
        self.recalc_target_calories()
        self.refresh_totals()

    def refresh_meals_panel(self):
        meals = get_meals_with_products_for_date(date.today())
        self.meals_panel.update_meals(meals)

    def on_delete_meal(self, meal_id: int):
        delete_meal(meal_id)
        self.refresh_totals()
