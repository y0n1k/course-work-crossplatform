import tkinter as tk
from tkinter import ttk
from typing import Callable, List, Optional
from models.product import Product


class SearchPanel(tk.Frame):
    def __init__(
        self,
        master,
        on_search: Callable[[str], None],
        on_select_product: Callable[[Optional[Product]], None],
        **kwargs
    ):
        super().__init__(master, **kwargs)
        self.on_search = on_search
        self.on_select_product = on_select_product
        self.products: List[Product] = []

        # Поле пошуку
        self.entry_query = ttk.Entry(self)
        self.entry_query.grid(row=0, column=0, sticky="ew", padx=(0, 5))

        self.entry_query.bind("<KeyRelease>", self._on_query_changed)

        self.btn_search = ttk.Button(self, text="Пошук", command=self._handle_search)
        self.btn_search.grid(row=0, column=1)

        # Список результатів
        self.listbox = tk.Listbox(self, height=10)
        self.listbox.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(5, 0))
        self.listbox.bind("<<ListboxSelect>>", self._handle_select)

        # Налаштування розтягування
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=0)

    def _handle_search(self):
        query = self.entry_query.get()
        self.on_search(query)

    def _on_query_changed(self, event=None):
        query = self.entry_query.get()
        self.on_search(query)

    def update_results(self, products: List[Product]):
        self.products = products
        self.listbox.delete(0, tk.END)
        for p in products:
            self.listbox.insert(tk.END, p.name)

    def _handle_select(self, event=None):
        sel = self.listbox.curselection()
        if not sel:
            self.on_select_product(None)
            return
        idx = sel[0]
        if 0 <= idx < len(self.products):
            self.on_select_product(self.products[idx])
