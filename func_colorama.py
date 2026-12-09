from colorama import Fore, Style

# підкрашуєм текст в консолі шоб веселіше жилося
def test_colorama():
    # виводим зелений текст через колораму
    print(Fore.GREEN + "colorama зелений рядок" + Style.RESET_ALL)
