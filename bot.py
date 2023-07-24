import asyncio
from aiogram.types import Message
from aiogram.filters import CommandStart
from create_bot import dp, bot
from handlers import handlers_codeword


about = """
Привет - это чат бот, который отправляет материал по кодовым словам, введите кодовое слово
"""

async def main():

    @dp.message(CommandStart())
    async def echo(message: Message):
        await message.answer(text=about)

    dp.include_router(handlers_codeword.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
