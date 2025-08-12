import json

def read_json(file_path):
    # Читаем существующий файл
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def check_user(user_id):
    users = read_json('data/users.json')  # Загружаем данные
    return str(user_id) in users  # Проверяем, есть ли такой ID

def write_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
