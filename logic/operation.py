from colorama import Fore, Back, Style, init
from tabulate import tabulate
from data.database_spusku import routes
from logic.kasire_mod import sell_ticket, show_sold_tickets
from logic.admin_mod import add_route, admin_login, delete_route, show_routes, show_deleted_routes
from logic.pasanger_mod import buy_ticket, show_my_tickets

init(convert=False, strip=False)


def pause():
    """Пауза перед продовженням."""
    input("\nНатисніть Enter для продовження...")


def color_seats(seats):
    if seats >= 35:
        bg = Back.GREEN
    elif 25 <= seats < 35:
        bg = Back.LIGHTYELLOW_EX
    elif 15 <= seats < 25:
        bg = Back.YELLOW
    else:
        bg = Back.RED
    return f"{bg}{Fore.BLACK} {seats} {Style.RESET_ALL}"


def color_price(price):
    if price >= 600:
        bg = Back.RED
    elif 450 <= price < 600:
        bg = Back.LIGHTYELLOW_EX
    else:
        bg = Back.GREEN
    return f"{bg}{Fore.BLACK} {price} {Style.RESET_ALL}"


def print_routes_table(routes_list):
    if not routes_list:
        print("Маршрутів немає.")
        return

    headers = {
        "id": "ID",
        "from": "Звідки",
        "to": "Куди",
        "time": "Час",
        "price": "Ціна",
        "free_seats": "Вільні місця",
    }

    colored_routes = []
    for route in routes_list:
        colored_routes.append({
            "id": f"{Back.GREEN}{Fore.BLACK} {route['id']} {Style.RESET_ALL}",
            "from": route["from"],
            "to": route["to"],
            "time": route["time"],
            "price": color_price(route["price"]),
            "free_seats": color_seats(route["free_seats"]),
        })

    print(tabulate(colored_routes, headers=headers, tablefmt="grid"))


def admin_menu():
    """Меню адміністратора."""
    if not admin_login():
        return

    while True:
        print("=" * 30)
        print("МЕНЮ АДМІНІСТРАТОРА")
        print("1 - Переглянути маршрути")
        print("2 - Додати маршрут")
        print("3 - Видалити маршрут за ID")
        print("4 - Переглянути видалені маршрути")
        print("5 - Назад")
        print("=" * 30)

        choice = input("Виберіть дію: ").strip()

        match choice:
            case "1":
                print_routes_table(routes)
                pause()
            case "2":
                print("Додавання маршруту...")
                add_route()
                pause()
            case "3":
                print("Видалення маршруту...")
                delete_route()
                pause()
            case "4":
                print("Видалені маршрути:")
                show_deleted_routes()
                pause()
            case "5":
                return
            case _:
                print("Невірний пункт меню")
                pause()


def cashier_menu():
    """Меню касира."""
    while True:
        print("=" * 30)
        print("МЕНЮ КАСИРА")
        print("1 - Переглянути маршрути")
        print("2 - Продати квитки")
        print("3 - Переглянути продані квитки")
        print("4 - Вийти")
        print("=" * 30)

        choice = input("Виберіть дію: ").strip()

        match choice:
            case "1":
                print_routes_table(routes)
                pause()
            case "2":
                print("Продаж квитків...")
                sell_ticket()
                pause()
            case "3":
                print("Перегляд проданих квитків...")
                show_sold_tickets()
                pause()
            case "4":
                return
            case _:
                print("Невірний пункт меню")
                pause()


def passenger_menu():
    """Меню пасажира."""
    while True:
        print("=" * 30)
        print("МЕНЮ ПАСАЖИРА")
        print("1 - Переглянути маршрути та купити квиток")
        print("2 - Переглянути куплені квитки")
        print("3 - Назад")
        print("=" * 30)

        choice = input("Виберіть дію: ").strip()

        match choice:
            case "1":
                buy_ticket()
                pause()
            case "2":
                show_my_tickets()
                pause()
            case "3":
                return
            case _:
                print("Невірний пункт меню")
                pause()


def main_menu():
    """Головне меню системи."""
    while True:
        print("=" * 30)
        print("ГОЛОВНЕ МЕНЮ")
        print("1 - Меню Пасажира")
        print("2 - Меню Адміністратора")
        print("3 - Меню Касира")
        print("4 - Вихід")
        print("=" * 30)

        choice = input("Виберіть дію: ").strip()

        match choice:
            case "1":
                passenger_menu()
            case "2":
                admin_menu()
            case "3":
                cashier_menu()
            case "4":
                print("Вихід з програми...")
                return
            case _:
                print("Невірний пункт меню")
                pause()