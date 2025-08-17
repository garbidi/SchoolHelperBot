from utils.file_manager import read_json
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove


def classes_keyboard():
    classes = read_json("data/school_structure.json")["classes"]

    # Разбиваем список классов на подсписки по 3 элемента
    rows = [classes for i in range(0, len(classes), 3)]

    # Создаем клавиатуру с группировкой
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=class_name) for class_name in row]
            for row in rows
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return keyboard


def remove_buttons():
    keyboard = ReplyKeyboardRemove()
    return keyboard


def days_keyboard():
    days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница"]
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=day) for day in days],
            [KeyboardButton(text="🔄 Вся неделя")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

    return keyboard


# В keyboards.py
def subjects_keyboard(user_class: str):
    # Загружаем список предметов для конкретного класса
    school_data = read_json("data/school_structure.json")["classes"]
    subjects = school_data[user_class]["subjects"]

    # Разбиваем на ряды по 2 предмета
    rows = [subjects[i:i + 2] for i in range(0, len(subjects), 2)]

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=subject) for subject in row]
            for row in rows
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
    return keyboard