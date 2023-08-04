import asyncio
from aiogram import F
from data_base.like_dislike_base import not_null_value_dict, poll
from aiogram.types import Message
from aiogram.filters import CommandStart
from create_bot import dp, bot, admin_id, password_for_table
from handlers import handlers_codeword


text_command_start = """
Напишите кодовое слово:
"""


async def main():

    # команда старт
    @dp.message(CommandStart())
    async def echo(message: Message):
        await message.answer(text=text_command_start)
        await bot.send_message(chat_id=admin_id, text=str(message.chat.id))

    # команда для показа таблицы с голосованием
    @dp.message(F.text == password_for_table)
    async def test(message: Message):
        try:
            await message.answer(text=not_null_value_dict(poll))
        except:
            await message.answer(text='Пустая таблица')

    dp.include_router(handlers_codeword.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
