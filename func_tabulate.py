from tabulate import tabulate

# малюєм просту табличку без мороки
def test_tabulate():
    data = [["Іван", 19], ["Марія", 18]]
    # виводим табличку зі списку
    print(tabulate(data, headers=["Ім'я", "Вік"]))
