from connect import get_connection


# Загрузить функции и процедуры в БД
def setup_db():
    conn = get_connection()
    cur = conn.cursor()
    for filename in ["functions.sql", "procedures.sql"]:
        with open(filename, encoding="utf-8") as f:
            cur.execute(f.read())
    conn.commit()
    conn.close()
    print("Функции и процедуры загружены в БД.")


# 1. Поиск по паттерну
def search_contacts():
    pattern = input("Введи имя, фамилию или телефон: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM search_contacts(%s)", (pattern,))
    rows = cur.fetchall()
    conn.close()
    if not rows:
        print("Ничего не найдено.")
    else:
        for row in rows:
            print(f"ID:{row[0]}  {row[1]} {row[2]}  {row[3]}")


# 2. Upsert — добавить или обновить
def upsert_contact():
    first = input("Имя: ")
    last  = input("Фамилия: ")
    phone = input("Телефон: ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CALL upsert_contact(%s, %s, %s)", (first, last, phone))
    conn.commit()
    conn.close()
    print("Контакт добавлен или обновлён.")


# 3. Добавить много контактов сразу
def bulk_insert():
    names  = input("Имена через запятую: ").split(",")
    phones = input("Телефоны через запятую: ").split(",")
    names  = [n.strip() for n in names]
    phones = [p.strip() for p in phones]
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CALL bulk_insert(%s, %s)", (names, phones))
    conn.commit()
    conn.close()
    print("Готово. Некорректные данные показаны выше.")


# 4. Пагинация
def get_paginated():
    page      = int(input("Номер страницы: "))
    page_size = int(input("Контактов на странице: "))
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM get_contacts_paginated(%s, %s)", (page, page_size))
    rows = cur.fetchall()
    conn.close()
    if not rows:
        print("Нет данных.")
    else:
        for row in rows:
            print(f"ID:{row[0]}  {row[1]} {row[2]}  {row[3]}")


# 5. Удалить по имени или телефону
def delete_contact():
    first = input("Имя (или оставь пустым): ")
    phone = input("Телефон (или оставь пустым): ")
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CALL delete_contact(%s, %s)", (first or None, phone or None))
    conn.commit()
    conn.close()
    print("Контакт удалён.")


# Меню
def main():
    setup_db()
    while True:
        print("\n1. Найти контакт")
        print("2. Добавить / обновить контакт")
        print("3. Добавить много контактов")
        print("4. Показать по страницам")
        print("5. Удалить контакт")
        print("0. Выход")
        choice = input("Выбор: ")

        if choice == "1":
            search_contacts()
        elif choice == "2":
            upsert_contact()
        elif choice == "3":
            bulk_insert()
        elif choice == "4":
            get_paginated()
        elif choice == "5":
            delete_contact()
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
