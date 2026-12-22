import mysql.connector
from mysql.connector import Error
from getpass import getpass


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Введите пароль MySQL: "),
        database="travel_sales"
    )


def show_tours(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM tours")
    tours = cursor.fetchall()

    print("\n--- СПИСОК ТУРОВ ---")
    if not tours:
        print("Туры пока не добавлены.")
    for tour in tours:
        print(
            f"ID: {tour[0]} | {tour[1]} | "
            f"Страна: {tour[2]} | Цена: {tour[3]} | "
            f"Мест: {tour[4]}"
        )
    cursor.close()


def add_customer(connection):
    name = input("ФИО клиента: ")
    phone = input("Телефон: ")
    email = input("Email: ")

    cursor = connection.cursor()
    sql = """
        INSERT INTO customers (full_name, phone, email)
        VALUES (%s, %s, %s)
    """
    cursor.execute(sql, (name, phone, email))
    connection.commit()

    print("Клиент успешно добавлен!")
    cursor.close()


def add_tour(connection):
    title = input("Название тура: ")
    country = input("Страна: ")
    price = float(input("Цена: "))
    places = int(input("Количество мест: "))

    cursor = connection.cursor()
    sql = """
        INSERT INTO tours (title, country, price, available_places)
        VALUES (%s, %s, %s, %s)
    """
    cursor.execute(sql, (title, country, price, places))
    connection.commit()

    print("Тур успешно добавлен!")
    cursor.close()


def create_order(connection):
    customer_id = int(input("ID клиента: "))
    tour_id = int(input("ID тура: "))

    cursor = connection.cursor()
    cursor.execute(
        "SELECT available_places FROM tours WHERE id = %s",
        (tour_id,)
    )
    tour = cursor.fetchone()

    if tour is None or tour[0] <= 0:
        print("Тур не найден или свободных мест нет.")
        cursor.close()
        return

    cursor.execute(
        "INSERT INTO orders (customer_id, tour_id) VALUES (%s, %s)",
        (customer_id, tour_id)
    )
    cursor.execute(
        "UPDATE tours SET available_places = available_places - 1 "
        "WHERE id = %s",
        (tour_id,)
    )

    connection.commit()
    print("Заказ успешно оформлен!")
    cursor.close()


def show_orders(connection):
    cursor = connection.cursor()
    sql = """
        SELECT orders.id, customers.full_name,
               tours.title, orders.order_date, orders.status
        FROM orders
        JOIN customers ON orders.customer_id = customers.id
        JOIN tours ON orders.tour_id = tours.id
        ORDER BY orders.id DESC
    """
    cursor.execute(sql)

    print("\n--- ЗАКАЗЫ ---")
    for order in cursor.fetchall():
        print(
            f"Заказ №{order[0]} | Клиент: {order[1]} | "
            f"Тур: {order[2]} | Дата: {order[3]} | "
            f"Статус: {order[4]}"
        )
    cursor.close()


def main():
    try:
        connection = connect_db()
        print("\nСИСТЕМА АВТОМАТИЗАЦИИ ПРОДАЖ ТУРОВ")

        while True:
            print("\n1. Просмотреть туры")
            print("2. Добавить клиента")
            print("3. Добавить тур")
            print("4. Оформить заказ")
            print("5. Просмотреть заказы")
            print("0. Выход")

            choice = input("Выберите действие: ")

            if choice == "1":
                show_tours(connection)
            elif choice == "2":
                add_customer(connection)
            elif choice == "3":
                add_tour(connection)
            elif choice == "4":
                create_order(connection)
            elif choice == "5":
                show_orders(connection)
            elif choice == "0":
                break
            else:
                print("Неверный пункт меню.")

        connection.close()
        print("Работа программы завершена.")

    except Error as error:
        print(f"Ошибка базы данных: {error}")
      if __name__ == "__main__":
    main()
