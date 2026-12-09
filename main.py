# імпортуєм всі 10 функцій зовнішніх бібліотек
from func_requests import test_requests
from func_colorama import test_colorama
from func_tqdm import test_tqdm
from func_tabulate import test_tabulate
from func_humanize import test_humanize
from func_faker import test_faker
from func_rich import test_rich
from func_termcolor import test_termcolor
from func_pytz import test_pytz
from func_pyfiglet import test_pyfiglet

# імпортуєм 5 функцій стандартних вбудованих бібліотек
from func_math import test_math
from func_random import test_random
from func_datetime import test_datetime
from func_os import test_os
from func_json import test_json

# головна точка входу: запускаєм по порядку всі функції
if __name__ == "__main__":
    # 10 зовнішніх (скачаних) бібліотек
    test_requests()
    test_colorama()
    test_tqdm()
    test_tabulate()
    test_humanize()
    test_faker()
    test_rich()
    test_termcolor()
    test_pytz()
    test_pyfiglet()

    # 5 вбудованих бібліотек пайтона
    test_math()
    test_random()
    test_datetime()
    test_os()
    test_json()
