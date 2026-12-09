# тут денні події (видача +5 інгредієнтів) і перевірка кінцівки (виграв чи програв)

import random
from exceptions import InventoryFullError
from inventory import add_item

ING_MAX_SLOTS = 25
ING_MAX_STACK = 25


def give_daily_ingredients(ing_inv, ingredients_pool, count=5):
    """Кожен ранок видає гравцю +5 рандомних інгредієнтів із пулу 200 штук"""
    print(f"\n--- РАНОК! Гільдія підігнала тобі +{count} інгредієнтів ---")
    try:
        if not ingredients_pool:
            raise ValueError("Пул інгредієнтів пустий!")

        got = []
        for _ in range(count):
            ing = random.choice(ingredients_pool)
            try:
                add_item(ing_inv, ing, 1, ING_MAX_SLOTS, ING_MAX_STACK)
                got.append(ing)
            except InventoryFullError:
                print(f"  [!] '{ing}' не вліз в інвентар — всі 25 слотів забиті, інгредієнт згнив на порозі!")

        if got:
            print("Ти отримав:")
            for item in got:
                print(f"  + {item}")
    except Exception as e:
        print(f"Помилка при видачі ранкових інгредієнтів: {e}")


def check_game_end(day, max_days, gold, target_gold):
    """
    Перевіряє чи закінчилась гра.
    Виграш: назбирав потрібну суму золота (віддав борг Гільдії і став Майстром).
    Програш: дні закінчились, а грошей не вистачило — Гільдія забрала лавку.
    """
    try:
        if gold >= target_gold:
            return "win"
        if day >= max_days:
            return "lose"
        return "continue"
    except Exception as e:
        print(f"Помилка перевірки кінцівки: {e}")
        return "continue"


def show_ending(status, gold, target_gold, day):
    """Виводить фінальну заставку (перемога або програш)"""
    try:
        print("\n==================================================")
        if status == "win":
            print("            ПЕРЕМОГА! ТИ КРАСАВЧИК!")
            print("==================================================")
            print(f"За {day} днів ти наварив зілля і заробив {gold} зол. (ціль була {target_gold} зол.)!")
            print("Ти повністю виплатив борг Гільдії Алхіміків, викупив власну лавку")
            print("і отримав звання Великого Майстра Котла! Тепер черга стоїть аж до замку.")
        elif status == "lose":
            print("            ПРОГРАШ... НЕ ПОВЕЗЛО")
            print("==================================================")
            print(f"Пройшло {day} днів, а в тебе тільки {gold} зол. із потрібних {target_gold} зол.")
            print("Прийшли колектори з Гільдії Алхіміків, опечатали твій котел і вигнали на болото")
            print("збирати мухомори. Нічого, в наступний раз точно пощастить!")
        else:
            print("Гра завершена достроково. Побачимось в лавці!")
        print("==================================================\n")
    except Exception as e:
        print(f"Не вдалось показати кінцівку: {e}")
