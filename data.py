# # # import sqlite3
# # # conn = sqlite3.connect('library.db')
# # # cur = conn.cursor()
# # # cur.execute("""
# # #             CREATE TABLE IF NOT EXISTS books (
# # #                id INTEGER PRIMARY KEY,
# # #                title TEXT,
# # #                author TEXT, 
# # #                year INTEGER
# # # )
# # # """)
# # # cur.execute("INSERT INTO books(title, author, year) VALUES (?, ?, ?)",
# # #                 ("Отцы и дети", 'Иван Сергеевич Тургенев', 1862))
# # # cur.execute("INSERT INTO books(title, author, year) VALUES (?, ?, ?)",               
# # #                 ("руслан и людмила", 'Александр Сергеевич Пушкин', 1820))
# # # conn.commit()
# # # print('\nВсе книги: ')
# # # for row in cur.execute("SELECT * FROM books"):
# # #     print(row)
# # # cur.execute("UPDATE books SET year = ? WHERE title = ?", (1950, "1984"))
# # # conn.commit()

# # # cur.execute("DELETE FROM books WHERE title = ?", ("учебник Python",))
# # # conn.commit()
# # # print("\nТолько название:")
# # # for row in cur.execute("SELECT title FROM books"):
# # #     print(row)

# # # cur.execute("ALTER TABLE books ADD COLUMN genre TEXT")

# # # cur.execute("UPDATE books SET genre = ? WHERE title = ?", ("роман", "война и мир"))
# # # cur.execute("UPDATE books SET genre = ? WHERE title = ?", ("фантастика", "1984"))
# # # conn.commit()

# # # print("\nТолько жагры:")
# # # for row in cur.execute("SELECT title FROM books"):
# # #     print(row)
# # # conn.close()
# # # conn = sqlite3.connect('readers.bd')
# # # cur.execute("""
# # #             CREATE TABLE IF NOT EXISTS books (
# # #                id INTEGER PRIMARY KEY,
# # #                name TEXT,
# # #                age INTEGER
# # # )
# # # """)
# # # cur.execute("INSERT INTO readers(name, age) VALUES (?, ?, ?)",
# # #               (" аделя ", 15))
# # # cur.execute("INSERT INTO readers(name, age) VALUES (?, ?, ?)",
# # #                ("асылбек", 16))
# # # cur.execute("INSERT INTO readers(name, age) VALUES (?, ?, ?)",
# # #                ("даниель", 14))
# # # conn.commit()
# # # print("\nВсе читатели старше 15 лет: ")
# # # for row in cur.execute("SELECT * FROM readers if age > 15"):
# # #     print(row)
# # # conn.commit()

# # contacts = ["aslan", "aibek", "adinai", "ainura", "aizada"]

# # def show_contacts():
# #     print("\nСписок контактов:")
# #     if not contacts:
# #         print("список пуст.")
# #     else:
# #         for i , name in enumerate(contacts, start = 1):
# #             print(f"{i}. {name}")

# # def add_contact():
# #     n_contact = input("введите имя для добавления:")
# #     contacts.append(n_contact)
# #     print("контакт добавлен")

# # def delete_contact():
# #     del_contact = input("введите имя для удаления:")
# #     if del_contact in contacts:
# #         contacts.remove(del_contact)
# #         print("контак удален")
# #     else:
# #         print("токого контакта нет")

# # def update_contact():
# #     old_contact = input("какое имя хотите обноваить:") 
    
# #     new_contact = input("введите имя для обновления:")


    
# import sqlite3
# conn = sqlite3.connect('store.db')
# cursor = conn.cursor()
# cursor.execute("""
#            CREATE TABLE IF NOT EXISTS clothes(
#              id INTEGER PRIMARY KEY,
#              name TEXT,
#              category TEXT, 
#              price INTEGER
# )
# """)

# conn.commit()
# def show_all():
#     cursor.execute("SELECT * FROM clothes")
#     items = cursor.fetchall()
#     if  items:
#         for item in items:
#             print(f"{item[0]}. {item[1]} - {item[2]} - {item[3]} сом")
#         else:
#             print("товаров пока нет")

# def get_item_info():
#     item_id = int(input("информация по ID товара: "))
#     cursor.execute("SELECT * FROM clothes WHERE id = ?,", (item_id))
#     item = cursor.fetchall()
#     if item:
#         items = item[0]
#         print(f"товар: {item[0]}, название: {item[1]}, категория: {item[2]}, цена: {item[3]} сом")
#     else:
#         print("товар с таким ID не найден")
# def add_item():
#     name = int(input("название: "))
#     category = int(input("категория: "))  
#     price = float(input("цена: "))
#     cursor.execute("INSERT INTO clothes(name, category, price) VALUES (?, ?, ?)", (name, category, price))
#     print("товар добавлен")
# def update_price():
#     item_id = int(input("ведите ID товара: "))
#     n_price = float(input("новая цена: "))
#     cursor.execute("UPDATE clothes  SET price = ? WHERE id = ?", (n_price, item_id))
#     conn.commit()
#     print("цена обнавлена")
# def delete_item():
#     item_id = int(input("ID товар: "))
#     cursor.execute("DELETE FROM clothes WHERE id = ?", (item_id))
#     conn.commit()
#     if cursor.execute:
#         print("товар удалён")
#     else:
#         print("такого ID нет")
# def cl_data():
#     clothes_data = [
#         ('футболка nike', 'футболка', 2500),
#         ('куртка adidas', 'куртка', 7800),
#         ('джинсы levis', 'джинсы', 4800),
#         ('кроссовки puma', 'обувь', 5600),
#         ('худи h&m', 'толстовка', 3300)
#     ]
# cursor.execute("INSERT INTO clothes(name, category, price) VALUES (?, ?, ?)", )

# conn.commit()
# print("начальные данные добавлены")



