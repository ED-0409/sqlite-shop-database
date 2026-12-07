import sqlite3
from pathlib import Path

# Путь к базе данных в корне проекта
DB_PATH = Path(__file__).resolve().parent / "shop.db"

# Категории и модели товаров
catalog = {
    "Electronics": ["Smartphone", "Tablet", "Camera", "Monitor", "Printer"],
    "Accessories": ["Mouse", "Keyboard", "USB Cable", "Charger", "Adapter"],
    "Audio": ["Headphones", "Speaker", "Microphone", "Soundbar", "Earbuds"],
    "Computing": ["Laptop", "SSD Drive", "RAM Module", "Router", "Webcam"],
    "Smart Home": ["Smart Bulb", "Smart Plug", "Sensor", "Smart Lock", "Camera Hub"],
    "Gaming": ["Gamepad", "Gaming Mouse", "Gaming Keyboard", "Console", "Gaming Headset"]
}

brands = ["Samsung", "Apple", "Sony", "Logitech", "Xiaomi"]

# Подключение к SQLite
connection = sqlite3.connect(DB_PATH)
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

# Генерируем 120 товаров: 6 категорий * 20 товаров
products = []

for category_index, (category, names) in enumerate(catalog.items()):
    for number in range(1, 21):
        name = names[(number - 1) % len(names)]
        brand = brands[(number + category_index) % len(brands)]

        sku = f"SKU-{category_index + 1:02d}-{number:03d}"
        full_name = f"{brand} {name} Model {number}"

        price = round(20 + number * 12.5 + category_index * 15, 2)
        stock = 5 + (number * 3) % 50

        products.append((
            sku, full_name, category, brand, price, stock
        ))

# Массовая вставка товаров
cursor.executemany("""
    INSERT OR IGNORE INTO products
    (sku, name, category, brand, price, stock)
    VALUES (?, ?, ?, ?, ?, ?)
""", products)

# Добавляем несколько демонстрационных заказов
orders = [
    ("SKU-01-001", "Alex", 2, "completed"),
    ("SKU-01-002", "Maria", 1, "completed"),
    ("SKU-02-003", "John", 3, "new"),
    ("SKU-03-004", "Anna", 1, "completed"),
    ("SKU-04-005", "Peter", 2, "processing"),
    ("SKU-05-006", "Kate", 1, "completed"),
    ("SKU-06-007", "David", 2, "new"),
    ("SKU-02-008", "Olga", 4, "completed"),
    ("SKU-03-009", "Max", 1, "processing"),
    ("SKU-04-010", "Elena", 2, "completed")
]

for sku, customer, quantity, status in orders:
    cursor.execute("""
        INSERT INTO orders
        (product_id, customer_name, quantity, status)
        SELECT id, ?, ?, ?
        FROM products
        WHERE sku = ?
    """, (customer, quantity, status, sku))

connection.commit()

# Проверяем результат
cursor.execute("SELECT COUNT(*) FROM products")
product_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM orders")
order_count = cursor.fetchone()[0]

print(f"Товаров в базе: {product_count}")
print(f"Заказов в базе: {order_count}")

connection.close()
print("Готово!")