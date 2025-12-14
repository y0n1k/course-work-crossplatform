# gui/meal_input_panel.py
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable


class MealInputPanel(tk.Frame):
    def __init__(
        self,
        master,
        on_add_meal: Callable[[float, str], None],
        **kwargs
    ):
        super().__init__(master, **kwargs)
        self.on_add_meal = on_add_meal

        self.lbl_product = ttk.Label(self, text="Обрана страва: -")
        self.lbl_product.grid(row=0, column=0, columnspan=2, sticky="w")

        ttk.Label(self, text="Вага (г):").grid(row=1, column=0, sticky="e", padx=(0, 5))
        self.entry_grams = ttk.Entry(self, width=10)
        self.entry_grams.grid(row=1, column=1, sticky="w")

        ttk.Label(self, text="Час прийому:").grid(row=2, column=0, sticky="e", padx=(0, 5), pady=(5, 0))
        self.cmb_meal_type = ttk.Combobox(
            self,
            values=["Сніданок", "Перекус", "Обід", "Вечеря"],
            state="readonly",
            width=15
        )
        self.cmb_meal_type.current(0)
        self.cmb_meal_type.grid(row=2, column=1, sticky="w", pady=(5, 0))

        self.btn_add = ttk.Button(self, text="Додати", command=self._handle_add)
        self.btn_add.grid(row=3, column=0, columnspan=2, pady=(10, 0))

    def set_selected_product(self, name: str):
        if name:
            self.lbl_product.config(text=f"Обрана страва: {name}")
        else:
            self.lbl_product.config(text="Обрана страва: -")

    def _handle_add(self):
        grams_text = self.entry_grams.get().strip()
        if not grams_text:
            messagebox.showwarning("Помилка введення.", "Будь ласка, введіть вагу (г).")
            return
        try:
            grams = float(grams_text)
        except ValueError:
            messagebox.showwarning("Помилка введення.", "Вага має бути задана числом.")
            return

        meal_type = self.cmb_meal_type.get()
        if not meal_type:
            messagebox.showwarning("Помилка введення.", "Будь ласка, оберіть час прийому їжі")
            return

        # викликаємо callback, який уже знає про вибраний продукт
        self.on_add_meal(grams, meal_type)
        self.entry_grams.delete(0, tk.END)
