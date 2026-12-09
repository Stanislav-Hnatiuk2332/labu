import requests

# робим простий get-запит через requests шоб перевірити зв'язок
def test_requests():
    # смикаєм тестовий урл і дивимось який код повернуло
    res = requests.get("https://httpbin.org/status/200")
    print("requests код:", res.status_code)
