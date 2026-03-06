import sqlite3
from datetime import datetime

# Имя файла базы данных
import os
DB_NAME = os.path.join(os.path.dirname(__file__), "todo.db")


def add_completion_field():
    """Добавление нового поля для отслеживания статуса выполнения задач"""
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    try:
        # Добавление колонки completed с значением по умолчанию 0
        cursor.execute("ALTER TABLE items ADD COLUMN completed INTEGER DEFAULT 0")
        print(f"Поле completed успешно добавлено в таблицу items на {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    except sqlite3.OperationalError as error:
        print(f"Ошибка при добавлении поля: {error}")

    connection.commit()
    connection.close()


if __name__ == "__main__":
    add_completion_field()