from aiogram.fsm.state import State, StatesGroup

class Registration(StatesGroup):
    waiting_for_last_name = State()
    waiting_for_first_name = State()
    waiting_for_class = State()

class Schedule(StatesGroup):
    choosing_day = State()

class AddHomework(StatesGroup):
    choosing_subject = State()
    entering_homework = State()