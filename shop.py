# тут лавка в кінці дня — продаємо наварені зіллячка за голду

from exceptions import InvalidChoiceError, NotEnoughItemsError
from inventory import remove_item, show_inventory

POTION_MAX_SLOTS = 10
POTION_MAX_STACK = 10


def end_of_day_shop(pot_inv, potions_pool, gold):
    """
    Відкривається в кінці кожного ігрового дня.
    Можна продати шось одне, продати всьо сразу, або залишить на завтра.
    Вертає оновлену кількість золота.
    """
    print("\n==========================================")
    print("   ВЕЧІР! ЧАС ВІДКРИВАТИ ЛАВКУ І ПРОДАВАТЬ")
    print("==========================================")

    if not pot_inv:
        print("В тебе нема жодного зілля на продаж... Покупці розійшлись.")
        return gold

    while True:
        try:
            show_inventory(pot_inv, "Зілля на продаж", POTION_MAX_SLOTS, POTION_MAX_STACK)
            print(f"\nТвоє золото зараз: {gold} зол.")
            print("1. Продати конкретне зілля")
            print("2. Продати ВСЕ зілля оптом")
            print("3. Закрити лавку і піти спати")

            choice = input("Шо робимо (1-3): ").strip()

            if choice == "3":
                print("Лавка закрита, йдемо спати...")
                break

            elif choice == "2":
                earned = 0
                # рахуємо і продаємо кожен слот
                while pot_inv:
                    slot = pot_inv[0]
                    p_name = slot["name"]
                    p_count = slot["count"]
                    price = potions_pool[p_name]["price"]
                    earned += price * p_count
                    remove_item(pot_inv, p_name, p_count)

                gold += earned
                print(f"Оце торгівля! Продав усе зілля і заробив +{earned} зол. Тепер в кишені {gold} зол.")
                break

            elif choice == "1":
                if not pot_inv:
                    print("Всьо вже продано!")
                    break

                try:
                    slot_num = int(input("Номер слота який хочеш продати: ").strip())
                except ValueError:
                    raise InvalidChoiceError("Номер слота має бути числом!")

                if slot_num < 1 or slot_num > len(pot_inv):
                    raise InvalidChoiceError("Нема такого слота!")

                target_slot = pot_inv[slot_num - 1]
                p_name = target_slot["name"]
                have_count = target_slot["count"]
                price = potions_pool[p_name]["price"]

                try:
                    qty = int(input(f"Скільки штук '{p_name}' продать (є {have_count}, ціна {price} зол/шт): ").strip())
                except ValueError:
                    raise InvalidChoiceError("Кількість має бути числом!")

                if qty <= 0:
                    raise InvalidChoiceError("Треба продавати хоча б 1 штуку!")
                if qty > have_count:
                    raise NotEnoughItemsError(f"В цьому слоті тільки {have_count} шт., а ти хочеш {qty}!")

                remove_item(pot_inv, p_name, qty)
                earned = price * qty
                gold += earned
                print(f"Продав {qty} шт. '{p_name}' за +{earned} зол.! Всього золота: {gold}")

                if not pot_inv:
                    print("Полиці пусті, все розкупили! Йдемо спати.")
                    break
            else:
                raise InvalidChoiceError("Такого пункту нема, вводь 1, 2 або 3!")

        except (InvalidChoiceError, NotEnoughItemsError) as e:
            print(f"[ЛАВКА]: {e}")
        except KeyError as e:
            print(f"[ЛАВКА]: Не знайшов ціну для зілля {e}!")
        except Exception as e:
            print(f"[ЛАВКА]: Шось заглючило в торгівлі: {e}")

    return gold
