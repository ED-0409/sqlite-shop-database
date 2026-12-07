
import sqlite3
from pathlib import Path

# Connexion à la base de données shop.db
DB_PATH = Path(__file__).resolve().parent.parent / "shop.db"

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()
#Безопасность SQL — SQL Injection

#По заданию необходимо показать один небезопасный пример и рядом правильный вариант.
#Для этого используем Python и библиотеку sqlite3.

#Небезопасный вариант
#Представим, что пользователь вводит название товара для поиска.

product_name = input("Введите название товара: ")

query = (
    "SELECT * FROM products "
    + "WHERE name = '" + product_name + "'"
)

cursor.execute(query)

#В чем проблема? Пользовательский ввод напрямую добавляется в SQL-команду.
#Злоумышленник может вместо обычного названия передать специально сформированную SQL-строку, которая изменит смысл запроса.
#Это называется SQL Injection. 

#Безопасный вариант — параметризация
#Теперь исправим проблему:

product_name = input("Введите название товара: ")

query = """
    SELECT *
    FROM products
    WHERE name = ?
"""

cursor.execute(query, (product_name,))

#В чём отличие?
#Вместо конкатенации мы используем placeholder ?.
#3начение передаётся отдельно от SQL-команды. SQLite воспринимает его как данные, а не как исполняемую часть SQL.
#Сравнение двух подходов.
#Опасно: Конкатенация строк. Пользовательский ввод непосредственно встраивается в SQL. Это создаёт риск SQL Injection.

#Правильно: Параметризация. SQL-команда и пользовательские значения передаются отдельно. Это защищает от SQL-инъекций при корректном использовании параметров.
connection.close()
