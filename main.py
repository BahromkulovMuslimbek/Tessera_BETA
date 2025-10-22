import asyncio
from aiogram import Bot, Dispatcher

from App.handlers import router


async def main():
    bot = Bot(token='8345242622:AAFeSocaOxoP6vfKyAZvgHr2yVDsR0TgR8k')
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)
    
    
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Бот выключен')