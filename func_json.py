import json

# стандартна конвертація в json
def test_json():
    data = {"student": "Тарас", "lab": 4}
    # робим рядок формату json
    json_str = json.dumps(data, ensure_ascii=False)
    print("json рядок:", json_str)
