from gui.main_window import MainWindow
from db.database import init_database
from db.products_repo import ensure_sample_data
from db.user_repo import load_user_settings, save_user_settings


def main():
    # Ініціалізуємо базу (створюємо таблиці, якщо їх немає)
    init_database()
    ensure_sample_data()

    # Запускаємо GUI
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()
