import humanize

# переводим страшні цифри в нормальні людські байти
def test_humanize():
    # робить з велетенського числа кілобайти чи мегабайти
    print("humanize розмір:", humanize.naturalsize(10485760))
