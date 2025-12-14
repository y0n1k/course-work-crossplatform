import tkinter as tk
from tkinter import ttk
from typing import Dict, Optional


class SummaryPanel(tk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        # Базові норми — запасний варіант, щоб не було нулів
        self.norms = {
            "calories": 2000.0,
            "protein": 75.0,
            "fat": 70.0,
            "carbs": 260.0,
            "fiber": 25.0,
        }

        self.var_cal = tk.StringVar(value="0")
        self.var_protein = tk.StringVar(value="0")
        self.var_fat = tk.StringVar(value="0")
        self.var_carbs = tk.StringVar(value="0")
        self.var_fiber = tk.StringVar(value="0")

        self.var_target_cal = tk.StringVar(value="-")
        self.var_remaining_cal = tk.StringVar(value="-")

        ttk.Label(self, text="Підсумок:").grid(row=0, column=0, columnspan=2, sticky="w")

        ttk.Label(self, text="Калорії:").grid(row=1, column=0, sticky="e")
        self.lbl_cal_value = ttk.Label(self, textvariable=self.var_cal)
        self.lbl_cal_value.grid(row=1, column=1, sticky="w")

        ttk.Label(self, text="Білок (г):").grid(row=2, column=0, sticky="e")
        self.lbl_protein_value = ttk.Label(self, textvariable=self.var_protein)
        self.lbl_protein_value.grid(row=2, column=1, sticky="w")

        ttk.Label(self, text="Жири (г):").grid(row=3, column=0, sticky="e")
        self.lbl_fat_value = ttk.Label(self, textvariable=self.var_fat)
        self.lbl_fat_value.grid(row=3, column=1, sticky="w")

        ttk.Label(self, text="Вуглеводи (г):").grid(row=4, column=0, sticky="e")
        self.lbl_carbs_value = ttk.Label(self, textvariable=self.var_carbs)
        self.lbl_carbs_value.grid(row=4, column=1, sticky="w")

        ttk.Label(self, text="Клітковина (г):").grid(row=5, column=0, sticky="e")
        self.lbl_fiber_value = ttk.Label(self, textvariable=self.var_fiber)
        self.lbl_fiber_value.grid(row=5, column=1, sticky="w")

        ttk.Label(self, text="Ціль:").grid(row=6, column=0, sticky="e", pady=(10, 0))
        self.lbl_target_cal = ttk.Label(self, textvariable=self.var_target_cal)
        self.lbl_target_cal.grid(row=6, column=1, sticky="w", pady=(10, 0))

        ttk.Label(self, text="Лишилося:").grid(row=7, column=0, sticky="e")
        self.lbl_remaining_cal = ttk.Label(self, textvariable=self.var_remaining_cal)
        self.lbl_remaining_cal.grid(row=7, column=1, sticky="w")

    def _format_with_percent(self, value: float, norm: float) -> (str, bool):
        if norm > 0:
            perc = value / norm * 100.0
        else:
            perc = 0.0
        text = f"{value:.1f} ({perc:.0f}%)"
        over = perc > 100.0 + 1e-9
        return text, over

    def _apply_style(self, label: ttk.Label, over: bool):
        if over:
            label.configure(foreground="red", font=("TkDefaultFont", 10, "bold"))
        else:
            label.configure(foreground="black", font=("TkDefaultFont", 10, "normal"))

    def update_totals(
        self,
        totals: Dict[str, float],
        target_calories: Optional[float] = None,
        norms: Optional[Dict[str, float]] = None
    ):
        # Якщо передали персональні норми — оновлюємо
        if norms is not None:
            for key in ["protein", "fat", "carbs", "fiber"]:
                if key in norms and norms[key] > 0:
                    self.norms[key] = norms[key]

        # Калорійна норма — або з target_calories, або зі старої self.norms
        if target_calories is not None and target_calories > 0:
            self.norms["calories"] = target_calories

        # Калорії
        cal_text, cal_over = self._format_with_percent(
            totals["calories"], self.norms["calories"]
        )
        self.var_cal.set(cal_text)
        self._apply_style(self.lbl_cal_value, cal_over)

        # Білок
        protein_text, protein_over = self._format_with_percent(
            totals["protein"], self.norms["protein"]
        )
        self.var_protein.set(protein_text)
        self._apply_style(self.lbl_protein_value, protein_over)

        # Жири
        fat_text, fat_over = self._format_with_percent(
            totals["fat"], self.norms["fat"]
        )
        self.var_fat.set(fat_text)
        self._apply_style(self.lbl_fat_value, fat_over)

        # Вуглеводи
        carbs_text, carbs_over = self._format_with_percent(
            totals["carbs"], self.norms["carbs"]
        )
        self.var_carbs.set(carbs_text)
        self._apply_style(self.lbl_carbs_value, carbs_over)

        # Клітковина
        fiber_text, fiber_over = self._format_with_percent(
            totals["fiber"], self.norms["fiber"]
        )
        self.var_fiber.set(fiber_text)
        self._apply_style(self.lbl_fiber_value, fiber_over)

        # Ціль і залишок по калоріях
        if target_calories is not None and target_calories > 0:
            self.var_target_cal.set(f"{target_calories:.0f}")
            remaining = target_calories - totals["calories"]
            self.var_remaining_cal.set(f"{remaining:.0f}")
            over_total = remaining < 0
            self._apply_style(self.lbl_remaining_cal, over_total)
        else:
            self.var_target_cal.set("-")
            self.var_remaining_cal.set("-")
            self._apply_style(self.lbl_remaining_cal, False)
