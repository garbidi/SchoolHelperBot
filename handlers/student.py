from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from utils.file_manager import read_json, check_user, write_json
from utils.states import Registration, Schedule, AddHomework
from utils.keyboards import classes_keyboard, remove_buttons, days_keyboard

router = Router()

@router.message(Command("start"))
async def start(message: Message, state: FSMContext):
    user_id = str(message.from_user.id)
    users = read_json("data/users.json")

    if check_user(user_id):
        await message.answer(f"Привет, {users[user_id]['first_name']}!")
    else:
        await message.answer("Давай зарегистрируемся! Введи свою фамилию:")
        await state.set_state(Registration.waiting_for_last_name)


@router.message(Registration.waiting_for_last_name)
async def process_last_name(message: Message, state: FSMContext):
    # Сохраняем фамилию во временное хранилище (FSM)
    await state.update_data(last_name=message.text)
    # Меняем состояние на ожидание имени
    await message.answer("Отлично! Теперь введи своё имя:")
    await state.set_state(Registration.waiting_for_first_name)


@router.message(Registration.waiting_for_first_name)
async def process_first_name(message: Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await message.answer(
        "Выбери свой класс из списка:",
        reply_markup=classes_keyboard()  # Показываем кнопки
    )
    await state.set_state(Registration.waiting_for_class)


@router.message(Registration.waiting_for_class)
async def process_class(message: Message, state: FSMContext):
    valid_classes = read_json("data/school_structure.json")["classes"]

    if message.text not in valid_classes:
        await message.answer("Пожалуйста, выбери класс из списка кнопок!")
        return  # Прерываем функцию, если класс неверный

    user_data = await state.get_data()
    user_id = str(message.from_user.id)

    new_user = {
        "last_name": user_data["last_name"],
        "first_name": user_data["first_name"],
        "class": message.text,
        "role": "student"
    }

    users = read_json("data/users.json")
    users[user_id] = new_user
    write_json("data/users.json", users)

    await state.clear()
    await message.answer(
        f"Регистрация завершена, {user_data['first_name']}!",
        reply_markup=remove_buttons()  # Убираем кнопки
    )


@router.message(Command("schedule"))
async def schedule_command(message: Message, state: FSMContext):
    user_id = str(message.from_user.id)
    users = read_json("data/users.json")

    if user_id not in users:
        await message.answer("❌ Сначала зарегистрируйтесь через /start")
        return

    # Сохраняем класс пользователя в FSM
    await state.update_data(user_class=users[user_id]["class"])

    await message.answer(
        "📆 Выберите день недели:",
        reply_markup=days_keyboard()
    )
    await state.set_state(Schedule.choosing_day)


@router.message(Schedule.choosing_day)
async def show_day_schedule(message: Message, state: FSMContext):
    # 1. Получаем сохранённые данные
    user_data = await state.get_data()

    # 2. Загружаем расписание
    try:
        schedule = read_json(f"data/schedule_{user_data['user_class']}.json")
    except FileNotFoundError:
        await message.answer("📭 Расписание не найдено", reply_markup=remove_buttons())
        await state.clear()
        return

    # 3. Обрабатываем выбор
    if message.text == "🔄 Вся неделя":
        response = "📅 Ваше расписание:\n\n"
        for day, lessons in schedule.items():
            response += f"<b>{day}:</b>\n" + "\n".join(f"• {lesson}" for lesson in lessons) + "\n\n"
    elif message.text in schedule:
        response = f"📌 <b>{message.text}</b>:\n\n" + "\n".join(f"• {lesson}" for lesson in schedule[message.text])
    else:
        await message.answer("❌ Выберите день из списка")
        return

    # 4. Отправляем результат
    await message.answer(
        response,
        reply_markup=remove_buttons(),
        parse_mode="HTML"
    )
    await state.clear()


