# тут варимо зіллячка: можна строго по рецепту, а можна накидать шо попало і подивитись шо вийде

import random
from exceptions import (
    InventoryFullError,
    NotEnoughItemsError,
    InvalidChoiceError,
    BrewingFailError,
)
from inventory import add_item, remove_item, count_item, show_inventory

POTION_MAX_SLOTS = 10
POTION_MAX_STACK = 10
ING_MAX_SLOTS = 25
ING_MAX_STACK = 25


def show_recipes(potions_pool, ing_inv):
    """Показує книгу рецептів (всі 50 штук або тільки ті, на які вистачає інгредієнтів)"""
    try:
        print("\n--- КНИГА РЕЦЕПТІВ (всього 50 зіллячок) ---")
        print("1. Показати ВСІ 50 рецептів")
        print("2. Показати тільки ті, які можна зварити прямо зараз")
        choice = input("Шо вибираєш (1/2): ").strip()

        if choice not in ("1", "2"):
            raise InvalidChoiceError("Треба ввести 1 або 2!")

        potion_names = list(potions_pool.keys())
        found = 0

        for idx, name in enumerate(potion_names, start=1):
            info = potions_pool[name]
            r1, r2 = info["recipe"]
            price = info["price"]

            # перевіряємо чи є інгредієнти в рюкзаку
            if r1 == r2:
                can_brew = count_item(ing_inv, r1) >= 2
            else:
                can_brew = count_item(ing_inv, r1) >= 1 and count_item(ing_inv, r2) >= 1

            if choice == "2" and not can_brew:
                continue

            mark = "[МОЖНА ВАРИТИ!]" if can_brew else ""
            print(f"  {idx}. {name} ({price} зол.) = {r1} + {r2} {mark}")
            found += 1

        if found == 0:
            print("  На жаль, зараз на точний рецепт інгредієнтів не вистачає. Спробуй експериментальне варіння!")

    except InvalidChoiceError as e:
        print(f"Помилка вибору: {e}")
    except Exception as e:
        print(f"Шось не так з книгою рецептів: {e}")


def brew_by_recipe(ing_inv, pot_inv, potions_pool):
    """Варіння зілля строго по номеру рецепта з книги (1-50)"""
    try:
        potion_names = list(potions_pool.keys())
        raw = input(f"\nВведи номер рецепта (1-{len(potion_names)}) або 0 шоб вийти: ").strip()

        try:
            num = int(raw)
        except ValueError:
            raise InvalidChoiceError("Це не число! Вводь цифри.")

        if num == 0:
            print("Передумав варити, ну ладно.")
            return

        if num < 1 or num > len(potion_names):
            raise InvalidChoiceError(f"Нема такого рецепта! Є тільки від 1 до {len(potion_names)}.")

        potion_name = potion_names[num - 1]
        recipe = potions_pool[potion_name]["recipe"]
        r1, r2 = recipe[0], recipe[1]

        # перевіряємо чи хватає ресурсів
        if r1 == r2:
            if count_item(ing_inv, r1) < 2:
                raise NotEnoughItemsError(f"Треба 2x '{r1}', а в тебе стільки нема!")
        else:
            if count_item(ing_inv, r1) < 1:
                raise NotEnoughItemsError(f"Нема інгредієнта '{r1}'!")
            if count_item(ing_inv, r2) < 1:
                raise NotEnoughItemsError(f"Нема інгредієнта '{r2}'!")

        # пробуємо покласти зілля в інвентар, якшо місця нема — інгредієнти не пропадуть
        add_item(pot_inv, potion_name, 1, POTION_MAX_SLOTS, POTION_MAX_STACK)

        # забираємо інгредієнти
        remove_item(ing_inv, r1, 1)
        remove_item(ing_inv, r2, 1)

        print(f"Красава! Ти успішно зварив '{potion_name}' за рецептом!")

    except (InvalidChoiceError, NotEnoughItemsError, InventoryFullError) as e:
        print(f"[НЕ ВИЙШЛО]: {e}")
    except Exception as e:
        print(f"Якась дивна помилка при варінні: {e}")


def brew_experiment(ing_inv, pot_inv, potions_pool):
    """
    Експериментальне варіння: кидаєш будь-які 2 інгредієнти з інвентаря в котел.
    Може вийти якесь зілля з пулу 50 штук, а може і котел бабахнуть (15% шанс).
    """
    try:
        if not ing_inv:
            raise NotEnoughItemsError("В тебе пустий інвентар інгредієнтів, нема шо кидать в котел!")

        # перевіряємо чи взагалі є хоча б 2 штуки чогось
        total_ings = sum(slot["count"] for slot in ing_inv)
        if total_ings < 2:
            raise NotEnoughItemsError("Треба хоча б 2 інгредієнти шоб варити зілля!")

        show_inventory(ing_inv, "Твої інгредієнти", ING_MAX_SLOTS, ING_MAX_STACK)

        try:
            idx1 = int(input("\nВибери номер слота 1-го інгредієнта (0 - відміна): ").strip())
            if idx1 == 0:
                return
            idx2 = int(input("Вибери номер слота 2-го інгредієнта (можна той самий, 0 - відміна): ").strip())
            if idx2 == 0:
                return
        except ValueError:
            raise InvalidChoiceError("Треба вводити номер слота цифрою!")

        if idx1 < 1 or idx1 > len(ing_inv) or idx2 < 1 or idx2 > len(ing_inv):
            raise InvalidChoiceError("Такого слота нема в інвентарі!")

        ing1 = ing_inv[idx1 - 1]["name"]
        ing2 = ing_inv[idx2 - 1]["name"]

        # якшо вибрав один і той самий інгредієнт, треба мінімум 2 шт
        if ing1 == ing2 and count_item(ing_inv, ing1) < 2:
            raise NotEnoughItemsError(f"У тебе тільки 1 шт '{ing1}', а ти хочеш кинути 2!")

        # забираємо інгредієнти (кинули в котел!)
        remove_item(ing_inv, ing1, 1)
        remove_item(ing_inv, ing2, 1)

        # перевіряємо чи часом не вгадав точний рецепт
        matched_potion = None
        for p_name, info in potions_pool.items():
            if sorted(info["recipe"]) == sorted([ing1, ing2]):
                matched_potion = p_name
                break

        if matched_potion:
            result_potion = matched_potion
            print(f"ОГО! Ти випадково вгадав точний рецепт!")
        else:
            # 15% шанс шо експеримент провалиться і котел бабахне
            if random.random() < 0.15:
                raise BrewingFailError(
                    f"БАБАХ!! '{ing1}' і '{ing2}' не подружились — котел вибухнув, брови обгоріли, інгредієнти пропали!"
                )
            # якшо не бабахнуло — генеруємо зілля з пулу 50 штук на основі комбінації
            potion_names = list(potions_pool.keys())
            combo_key = "".join(sorted([ing1, ing2]))
            index = sum(ord(ch) for ch in combo_key) % len(potion_names)
            result_potion = potion_names[index]

        # пробуємо закинуть готове зілля в інвентар
        try:
            add_item(pot_inv, result_potion, 1, POTION_MAX_SLOTS, POTION_MAX_STACK)
            price = potions_pool[result_potion]["price"]
            print(f"Буль-буль... Готово! Ти наварив '{result_potion}' (ціна на ринку: {price} зол.)!")
        except InventoryFullError as e:
            # якшо нема місця під зілля — повертаємо інгредієнти назад шоб не обідно було
            add_item(ing_inv, ing1, 1, ING_MAX_SLOTS, ING_MAX_STACK)
            add_item(ing_inv, ing2, 1, ING_MAX_SLOTS, ING_MAX_STACK)
            raise InventoryFullError(f"{e} (інгредієнти повернув назад, не переживай)")

    except (InvalidChoiceError, NotEnoughItemsError, InventoryFullError, BrewingFailError) as e:
        print(f"[АЛХІМІЯ]: {e}")
    except Exception as e:
        print(f"Шось пішло не по плану в котлі: {e}")
