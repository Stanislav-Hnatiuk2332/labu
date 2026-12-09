# база з 4 юзерами: у кожного свій логін, пароль і свій список оцінок
users = {
    "ivan": {
        "password": "123",
        "grades": [10, 8, 4, 12, 3, 7, 5]
    },
    "olena": {
        "password": "admin",
        "grades": [12, 11, 10, 9, 8, 11]
    },
    "maks": {
        "password": "qwerty",
        "grades": [2, 4, 3, 1, 5, 4]
    },
    "yura": {
        "password": "0000",
        "grades": [6, 7, 10, 3, 2, 8, 5]
    }
}

# зчитуєм логін і пароль з консолі
login = input("Введіть логін: ")
password = input("Введіть пароль: ")

# провіряєм чи існує такий логін і чи підходить пароль
if login in users and users[login]["password"] == password:
    # дістаєм список оцінок саме цього юзера
    user_grades = users[login]["grades"]
    
    # показуєм всі його оцінки
    print("Всі оцінки:", user_grades)
    
    # змінні-лічильники для оцінок
    good_grades = 0  # для задовільних (від 5 до 12)
    bad_grades = 0   # для незадовільних (від 1 до 4)
    
    # циклом проходимся по кожній оцінці зі списку
    for grade in user_grades:
        if 5 <= grade <= 12:
            good_grades += 1  # плюсуєм задовільну
        elif 1 <= grade <= 4:
            bad_grades += 1   # плюсуєм незадовільну
            
    # виводим пораховані результати
    print("Задовільно (5-12):", good_grades)
    print("Незадовільно (1-4):", bad_grades)
else:
    # якщо логін або пароль неправильні
    print("Невірний логін або пароль!")
