from datetime import datetime
import pytz

# робота з часовими поясами
def test_pytz():
    # берем час по Києву
    kyiv_time = datetime.now(pytz.timezone("Europe/Kyiv"))
    print("pytz київський час:", kyiv_time.strftime("%H:%M:%S"))
