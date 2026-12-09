# виводим хеллоу ворлд
print("Hello, World!")

# создаєм перемінні різних типів
age = 18  # ціле число (int), типа скільки років
price = 49.99  # дробове число (float), обов'язково через крапку
name = "Тарас"  # стрічка (str) в лапках
is_student = True  # логічний тип (bool), True або False з великої букви
marks = [5, 4, 3, 5]  # список (list), можна міняти і пхати шо хоч
coords = (49.84, 24.03)  # кортеж (tuple), як список але фіг зміниш
unique_nums = {1, 2, 3, 3}  # множина (set), дублікати викидає сама
user = {"name": "Тарас", "course": 1}  # словник (dict), ключ і значення
empty = None  # пустота (NoneType), типа нема значення

# виводим значення кожної перемінної і її тип через type()
print(age, type(age))
print(price, type(price))
print(name, type(name))
print(is_student, type(is_student))
print(marks, type(marks))
print(coords, type(coords))
print(unique_nums, type(unique_nums))
print(user, type(user))
print(empty, type(empty))

# арифметика
a = 15
b = 4

print(a + b)  # плюс
print(a - b)  # мінус
print(a * b)  # помножити
print(a / b)  # поділити (завжди видає float)
print(a // b)  # поділити націло без хвостика
print(a % b)  # остача від ділення
print(a ** b)  # піднести в степінь

# порівняння (вертає True або False)
print(a == b)  # чи рівні (два дорівнює, бо одне то присвоєння)
print(a != b)  # не дорівнює
print(a > b)  # більше
print(a < b)  # менше
print(a >= 15)  # більше або рівно
print(b <= 2)  # менше або рівно

# логічні оператори
x = True
y = False

print(x and y)  # 'і' — правда тіки коли обоє True
print(x or y)  # 'або' — канає якщо хоч одне True
print(not x)  # 'не' — вивертає навпаки

# присвоєння зі скороченням
c = 10
c += 5  # додати 5 до того шо було
print(c)
c -= 3  # відняти 3
print(c)
c *= 2  # помножити на 2
print(c)
c /= 4  # поділити на 4
print(c)

# належність (in / not in)
items = ["хліб", "молоко", "масло"]
print("хліб" in items)  # перевіряєм чи є в списку
print("сік" not in items)  # перевіряєм чи нема

# ідентичність (is / is not)
list1 = [1, 2]
list2 = [1, 2]
list3 = list1
print(list1 is list2)  # False, бо хоч і однакові, але це різні об'єкти в пам'яті
print(list1 is list3)  # True, бо посилається на той самий список
print(empty is None)  # перевірка чи воно None
