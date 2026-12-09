from faker import Faker

# генеруєм фейкові дані шоб не вигадувати з голови
def test_faker():
    fake = Faker("uk_UA")
    # ліпим рандомне українське прізвище та ім'я
    print("faker ім'я:", fake.name())
