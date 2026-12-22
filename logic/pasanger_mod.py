from colorama import Fore, Back, Style, init
from tabulate import tabulate
from data.database_spusku import routes, tickets

init(convert=False, strip=False)


def pause():
    input("\nНатисніть Enter, щоб продовжити...")


def print_colored_routes(routes_list):
    """Виводить таблицю маршрутів із кольоровим підсвічуванням."""
    if not routes_list:
        print("Маршрутів немає.")
        return

    table = []
    for r in routes_list:
        price = r.get("price", 0)
        seats = r.get("free_seats", 0)

        # Колір фону для ціни та місць
        price_bg = Back.LIGHTRED_EX if 450 <= price <= 600 else Back.LIGHTYELLOW_EX
        seats_bg = Back.LIGHTRED_EX if seats < 5 else Back.LIGHTYELLOW_EX

        table.append([
            f"{Back.LIGHTYELLOW_EX}{Fore.BLACK} {r.get('id', '-')} {Style.RESET_ALL}",
            r.get("from", "-"),
            r.get("to", "-"),
            r.get("time", "-"),
            f"{price_bg}{Fore.BLACK} {price} грн {Style.RESET_ALL}",
            f"{seats_bg}{Fore.BLACK} {seats} {Style.RESET_ALL}",
        ])

    headers = ["ID", "Звідки", "Куди", "Час", "Ціна", "Вільні місця"]
    print(tabulate(table, headers=headers, tablefmt="grid"))


def buy_ticket():
    """Купівля квитків пасажиром з кольоровою таблицею."""
    print_colored_routes(routes)
    if len(routes) == 0:
        return

    try:
        route_id = int(input("Введіть ID маршруту: "))
        count = int(input("Кількість квитків (1-6): "))
    except ValueError:
        print("Будь ласка, введіть число!")
        return

    passenger_name = input("Введіть ПІБ: ").strip().title()
    if passenger_name == "":
        print("ПІБ не може бути порожнім!")
        return

    if route_id <= 0:
        print("ID маршруту має бути додатнім числом")
        return

    if count < 1 or count > 6:
        print("Можна купити від 1 до 6 квитків")
        return

    for route in routes:
        if route["id"] == route_id:
            if route["free_seats"] < count:
                print("Недостатньо вільних місць")
                return

            total_price = route["price"] * count
            route["free_seats"] -= count

            tickets.append({
                "route_id": route_id,
                "passenger": passenger_name,
                "count": count,
                "price": total_price
            })

            print(f"\nКвиток оформлено!")
            print(f"Пасажир: {passenger_name}")
            print(f"Сума до оплати: {total_price} грн")
            return

    print("Маршрут не знайдено")


def show_my_tickets():
    """Показує всі куплені квитки пасажира."""
    if len(tickets) == 0:
        print("Куплених квитків поки немає.")
        return

    table = []
    for t in tickets:
        route_info = "Невідомий маршрут"
        route_time = "-"
        for r in routes:
            if r["id"] == t["route_id"]:
                route_info = f"{r['from']} — {r['to']}"
                route_time = r["time"]
                break

        table.append([
            t["passenger"],
            t["route_id"],
            route_info,
            route_time,
            t["count"],
            f"{t['price']} грн"
        ])

    headers = ["Пасажир (ПІБ)", "ID рейсу", "Маршрут", "Час", "Кількість", "Сплачено"]
    print(tabulate(table, headers=headers, tablefmt="grid"))