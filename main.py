
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

# Создание таблицы
con.execute("""
CREATE TABLE IF NOT EXISTS marathons (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

# Исходные данные
data = [
    ("Мир фантастики", "Фантастика", 250),
    ("Книжная осень", "Роман", 180),
    ("Читаем классику", "Классика", 300),
    ("Космические истории", "Фантастика", 150),
    ("Любовь в книгах", "Роман", 220),
    ("Научный марафон", "Научная литература", 400),
    ("Галактика книг", "Фантастика", 350),
    ("Литературный вечер", "Классика", 120),
    ("Большое чтение", "Роман", 280),
    ("Наука вокруг нас", "Научная литература", 190),
]

count = con.execute(
    "SELECT COUNT(*) FROM marathons"
).fetchone()[0]

if count == 0:
    con.executemany(
        "INSERT INTO marathons (name, category, value) VALUES (?, ?, ?)",
        data
    )
    con.commit()

# Вывод всех записей
print("\nВсе записи:")
rows = con.execute(
    "SELECT * FROM marathons ORDER BY id"
).fetchall()

for row in rows:
    print(row)

# Выбор категории Фантастика
print("\nКатегория Фантастика:")
chosen_category = "Фантастика"

rows = con.execute(
    "SELECT * FROM marathons WHERE category = ?",
    (chosen_category,)
).fetchall()

for row in rows:
    print(row)

# Фильтр: больше 200 страниц
print("\nМарафоны больше 200 страниц:")
limit = 200

rows = con.execute(
    "SELECT * FROM marathons WHERE value > ?",
    (limit,)
).fetchall()

for row in rows:
    print(row)

# Сортировка по возрастанию
print("\nСортировка по количеству страниц:")
rows = con.execute(
    "SELECT * FROM marathons ORDER BY value ASC, id ASC"
).fetchall()

for row in rows:
    print(row)

# Изменение записи
record_id = 1
new_value = 275

con.execute(
    "UPDATE marathons SET value = ? WHERE id = ?",
    (new_value, record_id)
)
con.commit()

print("\nПосле изменения:")
print(con.execute(
    "SELECT * FROM marathons WHERE id = ?",
    (record_id,)
).fetchone())

# Удаление записи
record_id = 8

con.execute(
    "DELETE FROM marathons WHERE id = ?",
    (record_id,)
)
con.commit()

print("\nПосле удаления:")
for row in con.execute("SELECT * FROM marathons ORDER BY id"):
    print(row)

con.close()
