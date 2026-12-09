from datetime import datetime

# стандартний час і дата в системі
def test_datetime():
    # дивимось поточний час
    print("datetime зараз:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
