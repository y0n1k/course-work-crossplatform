import sys
from pathlib import Path


def get_project_root() -> Path:
    # Якщо програма запущена як .exe (PyInstaller)
    if getattr(sys, "frozen", False):
        # Папка, де лежить .exe
        return Path(sys.executable).parent

    # Звичайний режим (з інтерпретатора)
    return Path(__file__).resolve().parents[1]


def get_data_path(filename: str) -> Path:
    return get_project_root() / "data" / filename
