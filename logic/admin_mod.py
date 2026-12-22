import time
from colorama import Fore, Back, init
from data.database_spusku import admins, routes
from tabulate import tabulate


init(autoreset=True)

deleted_routes = []


def loading_bar(task_text="Виконання"):
    """Малює смугу завантаження від 0 до 100% на зеленому фоні."""
    total_steps = 25
    for i in range(total_steps + 1):
        percent = int((i / total_steps) * 100)
        filled = "█" * i
        empty = "░" * (total_steps - i)
        print(f"\r{Back.GREEN}{Fore.BLACK} {task_text}: [{filled}{empty}] {percent}% ", end="", flush=True)
        time.sleep(0.04)
    print()


def pause():
    input("\nНатисніть Enter, щоб продовжити...")


def admin_login(max_attempts=3):
    """Перевіряє пароль адміністратора."""
    attempts = 0
    while attempts < max_attempts:
        password = input("Введіть пароль адміністратора: ").strip()
        for admin in admins:
            if password == admin["password"]:
                print(f"Ласкаво просимо, {admin['name']} {admin['surname']}!")
                return True
        attempts += 1
        print(f"Невірний пароль. Залишилося спроб: {max_attempts - attempts}")
    print("Доступ заборонено.")
    return False


def print_routes_table(routes_list, empty_message="Маршрутів немає"):
    """Допоміжна функція для виведення таблиці маршрутів."""
    if not routes_list:
        print(empty_message)
        return

    table = []
    for route in routes_list:
        table.append([
            route.get("id", "-"),
            route.get("from", "-"),
            route.get("to", "-"),
            route.get("time", "-"),
            route.get("price", "-"),
            route.get("free_seats", "-"),
        ])

    headers = ["ID", "Звідки", "Куди", "Час", "Ціна", "Вільні місця"]
    print(tabulate(table, headers=headers, tablefmt="grid"))


def show_routes():
    """Виводить всі активні маршрути у вигляді таблиці."""
    print_routes_table(routes, "Активних маршрутів немає")


def show_deleted_routes():
    """Виводить всі видалені маршрути у вигляді таблиці."""
    print_routes_table(deleted_routes, "Історія видалених маршрутів порожня")


def add_route():
    """Додає новий маршрут у список."""
    try:
        route_id = int(input("Введіть ID маршруту: "))
        if route_id <= 0:
            print("ID має бути додатним числом")
            return

        for r in routes:
            if r["id"] == route_id:
                print("Маршрут з таким ID вже існує")
                return

        from_city = input("Місто відправлення: ").strip().capitalize()
        if not from_city.isalpha():
            print("Назва міста може містити лише літери")
            return

        to_city = input("Місто призначення: ").strip().capitalize()
        if not to_city.isalpha():
            print("Назва міста може містити лише літери")
            return

        time_dep = input("Час відправлення (HH:MM): ").strip()
        if len(time_dep) != 5 or time_dep[2] != ":":
            print("Час введено неправильно. Приклад: 09:30")
            return

        price = float(input("Ціна квитка: "))
        if price < 0:
            print("Ціна не може бути від'ємною")
            return

        free_seats = int(input("Кількість вільних місць: "))
        if free_seats < 0:
            print("Кількість місць не може бути від'ємною")
            return

        # Анімація завантаження перед збереженням
        loading_bar("Збереження маршруту")

        routes.append({
            "id": route_id,
            "from": from_city,
            "to": to_city,
            "time": time_dep,
            "price": price,
            "free_seats": free_seats,
        })
        print("Маршрут успішно додано!")

    except ValueError:
        print("Будь ласка, введіть числові значення")


def delete_route():
    """Видаляє маршрут зі списку та зберігає його в архів видалених."""
    try:
        if not routes:
            print("Маршрутів немає")
            return

        route_id = int(input("Введіть ID маршруту для видалення: "))
        if route_id <= 0:
            print("ID має бути додатним числом")
            return

        for route in routes:
            if route["id"] == route_id:
                # Анімація завантаження перед видаленням
                loading_bar("Видалення маршруту")

                routes.remove(route)
                deleted_routes.append(route)
                print("Маршрут успішно видалено")
                return

        print("Маршрут з таким ID не знайдено")

    except ValueError:
        print("Будь ласка, введіть число")