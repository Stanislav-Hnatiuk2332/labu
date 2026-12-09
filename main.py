# тягнемо наш декоратор з сусіднього файлу decorator.py
from decorator import log_decorator

# вішаєм собачку @log_decorator над функцією, шоб вона була декорована
@log_decorator
def calculate_something(x, y):
    # тіло самої функції, яка шось рахує
    print(f"Всередині функції рахуєм: {x} + {y}")
    return x + y

# ще одна проста функція для перевірки
@log_decorator
def greet(name):
    print(f"Здарова, {name}!")

if __name__ == "__main__":
    # викликаєм першу функцію
    res = calculate_something(10, 25)
    print("Результат:", res)
    
    print()
    
    # викликаєм другу функцію
    greet("Тарас")
