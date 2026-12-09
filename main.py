# головний файл гри — запускати треба саме його!
# Лаба 5: РПГ про алхіміка

from data_pool import get_ingredients_pool, get_potions_pool
from inventory import show_inventory
from alchemy import show_recipes, brew_by_recipe, brew_experiment
from shop import end_of_day_shop
from game_logic import give_daily_ingredients, check_game_end, show_ending
from exceptions import InvalidChoiceError

# головні налаштування гри
POTION_MAX_SLOTS = 10
POTION_MAX_STACK = 10
ING_MAX_SLOTS = 25
ING_MAX_STACK = 25

MAX_DAYS = 10        # скільки днів є на виплату боргу
TARGET_GOLD = 500    # скільки голди треба заробить шоб виграть


def main():
    """Основний цикл гри"""
    try:
        # підгружаємо базу на 200 інгредієнтів і 50 зіллячок
        ingredients_pool = get_ingredients_pool()
        potions_pool = get_potions_pool(ingredients_pool)

        if not ingredients_pool or not potions_pool:
            raise RuntimeError("Не вийшло загрузить базу інгредієнтів або зілля!")

        # два окремі інвентарі як по задачі
        ing_inv = []   # 25 слотів, стак по 25
        pot_inv = []   # 10 слотів, стак по 10

        gold = 0
        day = 1

        print("==================================================")
        print("      РПГ ГРА: АЛХІМІК НА МАКСИМАЛКАХ (ЛАБА 5)    ")
        print("==================================================")
        print(f"Привіт, алхіміку! Ти винен Гільдії {TARGET_GOLD} золота.")
        print(f"У тебе є {MAX_DAYS} днів, шоб наварить зілля і віддать борг.")
        print(f"В базі {len(ingredients_pool)} інгредієнтів і {len(potions_pool)} різних зіллячок.")
        print("Кожен ранок тобі дають +5 інгредієнтів, а ввечері можеш продавать зілля!")

        # головний цикл по дням
        while day <= MAX_DAYS:
            print(f"\n****************** ДЕНЬ {day} із {MAX_DAYS} ******************")
            print(f"Золото: {gold}/{TARGET_GOLD} зол. | Слоти зілля: {len(pot_inv)}/{POTION_MAX_SLOTS} | Слоти інгредієнтів: {len(ing_inv)}/{ING_MAX_SLOTS}")

            # кожен ігровий день видається +5 інгредієнтів
            give_daily_ingredients(ing_inv, ingredients_pool, count=5)

            # денне меню дій
            while True:
                try:
                    print(f"\n--- ДЕНЬ {day} | Золото: {gold}/{TARGET_GOLD} ---")
                    print("1. Подивитись інвентар інгредієнтів (25 слотів)")
                    print("2. Подивитись інвентар зілля (10 слотів)")
                    print("3. Відкрити книгу рецептів (50 зіллячок)")
                    print("4. Зварити зілля по рецепту")
                    print("5. Експериментальне варіння (кинуть будь-які 2 інгредієнти)")
                    print("6. Завершити день і піти в лавку продавати зілля")
                    print("0. Вийти з гри")

                    action = input("Твій вибір: ").strip()

                    if action == "1":
                        show_inventory(ing_inv, "Інвентар інгредієнтів", ING_MAX_SLOTS, ING_MAX_STACK)
                    elif action == "2":
                        show_inventory(pot_inv, "Інвентар зілля", POTION_MAX_SLOTS, POTION_MAX_STACK)
                    elif action == "3":
                        show_recipes(potions_pool, ing_inv)
                    elif action == "4":
                        brew_by_recipe(ing_inv, pot_inv, potions_pool)
                    elif action == "5":
                        brew_experiment(ing_inv, pot_inv, potions_pool)
                    elif action == "6":
                        # кінець дня -> відкриваємо лавку і продаємо зілля
                        gold = end_of_day_shop(pot_inv, potions_pool, gold)
                        break
                    elif action == "0":
                        show_ending("quit", gold, TARGET_GOLD, day)
                        return
                    else:
                        raise InvalidChoiceError("Нема такого пункту! Вводь цифру від 0 до 6.")

                except InvalidChoiceError as e:
                    print(f"[ПОМИЛКА]: {e}")
                except Exception as e:
                    print(f"[ШОСЬ ПІШЛО НЕ ТАК]: {e}")

            # перевіряємо в кінці дня чи виграв / програв
            status = check_game_end(day, MAX_DAYS, gold, TARGET_GOLD)
            if status in ("win", "lose"):
                show_ending(status, gold, TARGET_GOLD, day)
                break

            day += 1

    except KeyboardInterrupt:
        print("\n\nОй, ти нажав Ctrl+C — екстрений вихід з лабораторії! Бувай!")
    except Exception as e:
        print(f"\nКритична помилка гри: {e}")


if __name__ == "__main__":
    main()
