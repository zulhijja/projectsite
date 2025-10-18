# import sqlite3 #импортируем базу sqlite3

# conn = sqlite3.connect('school.db')



# '''Создаем соединение с базой данных:
# Если файла school.db нет - он создается
# если есть - Python  подключится к нему.
# conn = connection (соединение)'''

# cursor = conn.cursor()
# '''создаем курсор - объект, через который мы отправили SQL-запросы (типа CREATE, INSERT, SELECT) в базу.'''
# cursor.execute("""
#             CREATE TABLE IF NOT EXISTS students(
#                id INTEGER PRIMARY KEY,
#                name TEXT NOT NULL,
#                age INTEGER,
#                email TEXT
#                )
#                """)

# ''' Выполняем SQL-запрос, который создает табдицу students: 
# id INTEGER PRIMARY KEY -> колонка id, уникальная (нельзя два одинаковых)
# name TEXT NOT NULL -> значит обязательно должно быть значение
# age INTEGER -> возраст, можно хранить числа
# email TEXT ->  колонка для почты, текст
# IF NOT EXISTS -> создаст таблицу только если ее еще нет'''

# conn.commit()
# ''' Сохраняем все изменения в базе. Без этого они могут пропасть 
# (SQLite держит их в памяти, пока не сделать commit)'''

# conn.close()

# '''закрываем соеденение с базой, что бы освободить ресурсы'''

# cursor.execute("INSERT INTO students(name, age, email) VALUES (?, ?, ?)", ("азамат", 14, "a@ex.com"))

# conn.commit()
# print('\nВсе студенты: ')
# cursor.execute("SELECT * FROM students")
# rows = cursor.fetchall()
# for row in rows:
#     print(row)

# cursor.execute("UPDATE students SET age = 17 WHERE name = 'азамат'")
# conn.commit()

# print("\nпосле обновления возраста у медины: ")
# cursor.execute("SELECT * FROM students")
# rows = cursor.fetchall()
# for row in rows:
#     print(row)

# cursor.execute("DELETE FROM students WHERE name = 'Азамат'")
# conn.commit()
# print("\nПосле удаления Азамата: ")
# cursor.execute("SELECT * FROM students")
# rows = cursor.fetchall()
# for row in rows:
#     print(row)

# conn.close()
