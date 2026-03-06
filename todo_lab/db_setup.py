import sqlite3
from datetime import datetime

# Имя файла базы данных
import os
DB_NAME = os.path.join(os.path.dirname(__file__), "todo.db")


def configure_database():
    """Настройка структуры базы данных и добавление тестовых данных"""
    connection = sqlite3.connect(DATABASE)
    db_cursor = connection.cursor()

    # Создание таблицы для задач
    db_cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            task_id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    # Генерация тестовых данных
    sample_tasks = [
        ("Приготовить завтрак", 0),
        ("Прочитать книгу", 0),
        ("Погулять с собакой", 1),
        ("Посмотреть фильм", 0)
    ]

    # Добавление тестовых данных в таблицу
    db_cursor.executemany(
        "INSERT INTO items (task_name, completed) VALUES (?, ?)",
        sample_tasks
    )

    connection.commit()
    connection.close()

    print(f"База данных {DATABASE} успешно настроена с тестовыми записями!")


if __name__ == "__main__":
    configure_database()