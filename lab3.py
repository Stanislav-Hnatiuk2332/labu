# лямбда-функція шоб ліпити ціну в форматі ххх.ххгрн
format_price = lambda price: f"{price:.2f}грн"

# лямбда-функція шоб рахувати загальну суму кошика
calc_total = lambda cart_dict, prods: sum(prods[pid]["price"] * qty for pid, qty in cart_dict.items())

# наш склад: id товару, назва, ціна і скільки штук лишилось
products = {
    1: {"name": "Хліб", "price": 24.50, "stock": 10},
    2: {"name": "Молоко", "price": 38.00, "stock": 5},
    3: {"name": "Чіпси", "price": 55.90, "stock": 7},
    4: {"name": "Кола", "price": 32.00, "stock": 12}
}

# пароль від адмінки
admin_password = "admin"

# кошик покупця (id_товару: кількість)
cart = {}

# крутим безкінечний цикл шоб меню показувалось після кожної дії
while True:
    print("\n1 - Каталог товарів")
    print("2 - Додати в кошик")
    print("3 - Видалити з кошика")
    print("4 - Переглянути кошик і купити")
    print("5 - Вхід як адмін (залишки)")
    print("0 - Вийти")

    choice = input("Виберіть дію: ")

    if choice == "1":
        # показуєм всі товари через лямбду для ціни
        for pid, item in products.items():
            print(f"ID: {pid} | {item['name']} | Ціна: {format_price(item['price'])} | В наявності: {item['stock']} шт.")

    elif choice == "2":
        # додавання товару
        try:
            pid = int(input("Введіть ID товару: "))
            if pid not in products:
                print("Нема такого товару!")
                continue

            qty = int(input("Скільки штук: "))
            if qty <= 0:
                print("Кількість має бути більша за 0!")
                continue

            # дивимось скільки вже лежить в кошику і скільки є на складі
            already_in_cart = cart.get(pid, 0)
            if already_in_cart + qty > products[pid]["stock"]:
                print("На складі стіки нема!")
            else:
                cart[pid] = already_in_cart + qty
                print("Товар додано в кошик!")
        except ValueError:
            print("Треба вводити число, а не букви!")

    elif choice == "3":
        # видалення товару з кошика
        if not cart:
            print("Кошик і так пустий!")
            continue

        try:
            pid = int(input("Введіть ID товару для видалення: "))
            if pid in cart:
                del cart[pid]
                print("Товар викинули з кошика!")
            else:
                print("Цього товару в кошику не було!")
        except ValueError:
            print("Введіть нормальний числовий ID!")

    elif choice == "4":
        # перегляд кошика і покупка
        if not cart:
            print("Кошик пустий, нема шо купляти!")
            continue

        print("Ваш кошик:")
        for pid, qty in cart.items():
            item = products[pid]
            print(f"- {item['name']}: {qty} шт. по {format_price(item['price'])}")

        # рахуєм загальний чек через лямбду
        total = calc_total(cart, products)
        print("Всього до сплати:", format_price(total))

        confirm = input("Купляємо? (так/ні): ")
        if confirm.lower() == "так":
            # списуєм зі складу то шо купили
            for pid, qty in cart.items():
                products[pid]["stock"] -= qty
            cart.clear()
            print("Покупка успішна! Дякуємо!")
        else:
            print("Покупку скасовано.")

    elif choice == "5":
        # адмінка для перегляду залишків
        pwd = input("Введіть пароль адміна: ")
        if pwd == admin_password:
            print("Залишки на складі:")
            # лямбда шоб красиво відфільтрувати або пройтись по товарах
            list(map(lambda item: print(f"Товар: {item[1]['name']} | Залишок: {item[1]['stock']} шт."), products.items()))
        else:
            print("Пароль невірний!")

    elif choice == "0":
        print("Бувайте!")
        break

    else:
        print("Нема такого пункту в меню!")
