import pyfiglet

# робимо текст великими ascii буквами
def test_pyfiglet():
    # формуєм напис
    banner = pyfiglet.figlet_format("LAB 4")
    print("pyfiglet:")
    print(banner)
