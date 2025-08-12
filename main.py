import asyncio
from aiogram import Bot, Dispatcher


# Импортируем настройки и роутеры
from config import BOT_TOKEN, BOT_COMMANDS
from handlers import student, admin  # Импортируем наши обработчики


async def set_commands(bot: Bot):
    await bot.set_my_commands(BOT_COMMANDS)


async def main():
    # 1. Создаём бота и диспетчер
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Устанавливаем команды
    await set_commands(bot)

    # 2. Подключаем роутеры (наши обработчики команд)
    dp.include_router(student.router)  # Команды для учеников
    #dp.include_router(admin.router)  # Команды для админа

    # 3. Запускаем бота и пропускаем все накопленные сообщения
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())