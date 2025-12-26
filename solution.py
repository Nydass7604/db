import psycopg2

# Подключаемся и создаём таблицы (если нет)
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="octagon_db",
    user="octagon",
    password="12345"
)
cur = conn.cursor()

# Создаём таблицы
cur.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id SERIAL PRIMARY KEY,
        title VARCHAR(100)
    )
""")
cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id SERIAL PRIMARY KEY,
        title VARCHAR(100),
        description TEXT,
        price FLOAT,
        category_id INTEGER REFERENCES categories(id)
    )
""")
conn.commit()

# Заполняем данными (только если пусто)
cur.execute("SELECT COUNT(*) FROM categories")
if cur.fetchone()[0] == 0:
    cur.execute("INSERT INTO categories (title) VALUES ('Фантастика'), ('Детективы')")
    conn.commit()
    cur.execute("SELECT id FROM categories WHERE title = 'Фантастика'")
    cat1 = cur.fetchone()[0]
    cur.execute("SELECT id FROM categories WHERE title = 'Детективы'")
    cat2 = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO books (title, description, price, category_id) VALUES
        ('1984', 'Антиутопия', 500.0, %s),
        ('Мастер и Маргарита', 'Роман', 600.0, %s),
        ('Шерлок Холмс', 'Детектив', 450.0, %s)
    """, (cat1, cat1, cat2))
    conn.commit()

# Выводим
cur.execute("SELECT title, description, price FROM books")
print("=== Книги ===")
for row in cur.fetchall():
    print(f"{row[0]} | {row[1]} | {row[2]} руб.")

cur.close()
conn.close()