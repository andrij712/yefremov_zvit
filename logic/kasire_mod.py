from tabulate import tabulate
from data.database_spusku import cashiers, routes, tickets


def cashier_login(max_attempts=3):
    """Авторизація касира."""
    attempts = 0
    while attempts < max_attempts:
        password = input("Введіть пароль касира: ").strip()
        for cashier in cashiers:
            if password == cashier["password"]:
                print(f"Ласкаво просимо, {cashier['name']} {cashier['surname']}!")
                return True
        attempts += 1
        print(f"Невірний пароль. Залишилося спроб: {max_attempts - attempts}")
    print("Доступ заборонено.")
    return False


def show_routes():
    """Показати всі маршрути у вигляді таблиці."""
    if not routes:
        print("Маршрутів немає")
        return

    table = [
        [
            route["id"],
            route["from"],
            route["to"],
            route["time"],
            route["price"],
            route["free_seats"],
        ]
        for route in routes
    ]
    headers = ["ID", "Звідки", "Куди", "Час", "Ціна", "Вільні місця"]
    print(tabulate(table, headers=headers, tablefmt="grid"))


def sell_ticket():
    """Продаж квитків касиром."""
    show_routes()
    if not routes:
        return

    try:
        route_id = int(input("Введіть ID маршруту: "))
        passenger_name = input("Введіть ПІБ пасажира: ").strip().title()
        count = int(input("Кількість квитків (1-6): "))
    except ValueError:
        print("Будь ласка, введіть число!")
        return

    if passenger_name == "":
        print("ПІБ не може бути порожнім!")
        return
    if route_id <= 0:
        print("ID маршруту має бути додатнім числом")
        return
    if count < 1 or count > 6:
        print("Можна продати від 1 до 6 квитків")
        return

    for route in routes:
        if route["id"] == route_id:
            if route["free_seats"] < count:
                print("Недостатньо вільних місць")
                return
            total_price = route["price"] * count
            route["free_seats"] -= count
            tickets.append(
                {
                    "route_id": route_id,
                    "passenger": passenger_name,
                    "count": count,
                    "price": total_price,
                }
            )
            print(f"Квитки продано пасажиру: {passenger_name}")
            print(f"Сума до оплати: {total_price} грн")
            return

    print("Маршрут не знайдено")


def show_sold_tickets():
    """Показує всі продані квитки."""
    if not tickets:
        print("Квитків немає")
        return

    table = [
        [
            ticket["route_id"],
            ticket.get("passenger", "Невідомо"),
            ticket["count"],
            ticket["price"],
        ]
        for ticket in tickets
    ]
    headers = ["ID маршруту", "ПІБ пасажира", "К-сть квитків", "Ціна"]
    print(tabulate(table, headers=headers, tablefmt="grid"))