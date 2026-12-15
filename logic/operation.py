def pause():
    """Пауза перед продовженням."""
    input("\nНатисніть Enter для продовження... ")


def passenger_menu():
    """Меню пасажира."""
    while True:
        print("=" * 30)
        print("МЕНЮ ПАСАЖИРА")
        print("1 - Переглянути маршрути")
        print("2 - Купити квиток")
        print("3 - Назад")
        print("=" * 30)

        choice = input("Виберіть дію: ").strip()
        match choice:
            case "1":
                print("Перегляд маршрутів...")
                pause()
            case "2":
                print("Купівля квитка...")
                pause()
            case "3":
                return
            case _:
                print("Невірний пункт меню")
                pause()


def admin_menu():
    """Меню адміністратора."""
    while True:
        print("=" * 30)
        print("МЕНЮ АДМІНІСТРАТОРА")
        print("1 - Переглянути маршрути")
        print("2 - Додати маршрут")
        print("3 - Видалити маршрут за ID")
        print("4 - Назад")
        print("=" * 30)

        choice = input("Виберіть дію: ").strip()
        match choice:
            case "1":
                print("Перегляд маршрутів...")
                pause()
            case "2":
                print("Додавання маршруту...")
                pause()
            case "3":
                print("Видалення маршруту...")
                pause()
            case "4":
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
                print("Перегляд маршрутів...")
                pause()
            case "2":
                print("Продаж квитків...")
                pause()
            case "3":
                print("Перегляд проданих квитків...")
                pause()
            case "4":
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
                print("Вихід з програми")
                pause()
                return
            case _:
                print("Невірний пункт меню")
                pause()