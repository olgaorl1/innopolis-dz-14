import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from storage.memory import MemoryStorage
from handlers.chat import router, init_storage
from handlers.function_clean import router as clean_router
from handlers.function_clean import init_storage_clean

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    storage = MemoryStorage()

    init_storage_clean(storage)
    dp.include_router(clean_router)

    init_storage(storage)
    dp.include_router(router)

    @dp.startup()
    async def on_startup():
        print("Бот запущен.")

    @dp.shutdown()
    async def on_shutdown():
        print("Сохраняем базу пользователей...")
        storage.save()
        await bot.session.close()

    await dp.start_polling(bot, skip_updates=True)

if __name__ == "__main__":
    asyncio.run(main())