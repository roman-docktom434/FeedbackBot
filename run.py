from apscheduler.schedulers.asyncio import AsyncIOScheduler
from aiogram import Bot, Dispatcher
import asyncio

from mailing_logic.request_for_feedback import router as request_for_feedback_router
from handlers.my_last_purchases_handler import router as my_latest_purchases_router
from handlers.contact_support_handler import router as contact_support_router
from handlers.my_rating_handler import router as my_rating_router
from commands.buy_command import router as buy_command_router
from handlers.start_handler import router as start_handler

from mailing_logic.request_for_feedback import sent_feedback
from mysql.connect import Database
from config import BOT_TOKEN


dp = Dispatcher()
bot = Bot(token=BOT_TOKEN)

async def on_startup():
    await Database.create_pool()
    print("Пул соединений создан")

async def on_shutdown():
    await Database.close_pool()
    print("Пул соединений выключен")

async def main():

    dp.include_router(start_handler)
    dp.include_router(buy_command_router)
    dp.include_router(request_for_feedback_router)
    dp.include_router(my_latest_purchases_router)
    dp.include_router(my_rating_router)
    dp.include_router(contact_support_router)

    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    scheduler = AsyncIOScheduler()
    scheduler.add_job(sent_feedback, trigger='interval', minutes=1, args=(bot, dp))
    scheduler.start()

    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        print('Бот запущен')
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Бот выключен')