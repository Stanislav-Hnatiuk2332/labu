# тут вся логіка роботи з інвентарем (додать, забрати, подивитись)
# інвентар — це список слотів, кожен слот це словник {"name": "...", "count": число}

from exceptions import InventoryFullError, NotEnoughItemsError


def count_item(inventory, item_name):
    """Рахує скільки всього штук конкретного предмета є по всіх слотах"""
    try:
        total = 0
        for slot in inventory:
            if slot["name"] == item_name:
                total += slot["count"]
        return total
    except Exception as e:
        print(f"Помилка підрахунку предметів: {e}")
        return 0


def add_item(inventory, item_name, amount, max_slots, max_stack):
    """
    Кладе предмет в інвентар з урахуванням ліміту слотів і стаків.
    Зілля: 10 слотів, стак по 10.
    Інгредієнти: 25 слотів, стак по 25.
    """
    try:
        if amount <= 0:
            raise ValueError("Кількість має бути більша за нуль!")

        left = amount

        # спочатку перевіряємо чи влізе взагалі (щоб не поламать інвентар)
        free_space = 0
        for slot in inventory:
            if slot["name"] == item_name and slot["count"] < max_stack:
                free_space += (max_stack - slot["count"])

        free_slots = max_slots - len(inventory)
        free_space += free_slots * max_stack

        if free_space < amount:
            raise InventoryFullError(
                f"Нема місця в інвентарі для '{item_name}' (x{amount})! "
                f"Слотів: {len(inventory)}/{max_slots}, стак макс: {max_stack}"
            )

        # спершу докидаємо в існуючі неповні стаки
        for slot in inventory:
            if left == 0:
                break
            if slot["name"] == item_name and slot["count"] < max_stack:
                can_add = min(max_stack - slot["count"], left)
                slot["count"] += can_add
                left -= can_add

        # якшо ще лишилось — відкриваємо нові слоти
        while left > 0:
            if len(inventory) >= max_slots:
                raise InventoryFullError("Всьо, слоти закінчились!")
            put_now = min(max_stack, left)
            inventory.append({"name": item_name, "count": put_now})
            left -= put_now

        return True

    except InventoryFullError:
        # прокидаємо далі, хай там оброблять і скажуть юзеру
        raise
    except Exception as e:
        print(f"Якась біда при додаванні '{item_name}': {e}")
        return False


def remove_item(inventory, item_name, amount):
    """Забирає потрібну кількість предмета з інвентаря, пусті слоти видаляє"""
    try:
        if amount <= 0:
            raise ValueError("Не можна забрать 0 або мінус штук!")

        have = count_item(inventory, item_name)
        if have < amount:
            raise NotEnoughItemsError(
                f"Не вистачає '{item_name}': треба {amount}, а є тільки {have}"
            )

        left = amount
        # йдемо з кінця шоб зручно було видалять пусті слоти
        for i in range(len(inventory) - 1, -1, -1):
            if left == 0:
                break
            if inventory[i]["name"] == item_name:
                take = min(inventory[i]["count"], left)
                inventory[i]["count"] -= take
                left -= take
                if inventory[i]["count"] == 0:
                    inventory.pop(i)

        return True

    except NotEnoughItemsError:
        raise
    except Exception as e:
        print(f"Помилка при видаленні предмета '{item_name}': {e}")
        return False


def show_inventory(inventory, title, max_slots, max_stack):
    """Красиво виводить вміст інвентаря в консоль"""
    try:
        print(f"\n=== {title} (слотів зайнято: {len(inventory)}/{max_slots}, стак до {max_stack}) ===")
        if not inventory:
            print("  [тут пусто, хоч шаром покоти]")
            return

        for idx, slot in enumerate(inventory, start=1):
            print(f"  {idx}. {slot['name']} — {slot['count']}/{max_stack} шт.")
    except Exception as e:
        print(f"Не вийшло показати інвентар: {e}")
