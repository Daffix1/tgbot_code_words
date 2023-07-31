import asyncio
from aiogram.types import Message
from aiogram.filters import CommandStart
from create_bot import dp, bot, admin_id
from handlers import handlers_codeword


text_command_start = """
Напишите кодовое слово:
"""

async def main():

    @dp.message(CommandStart())
    async def echo(message: Message):
        await message.answer(text=text_command_start)
        await bot.send_message(chat_id=admin_id, text=str(message.chat.id))

    dp.include_router(handlers_codeword.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
