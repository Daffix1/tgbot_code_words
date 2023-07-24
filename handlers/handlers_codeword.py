from aiogram import Router
from aiogram.types import Message
from create_bot import bot
from handlers.dictionary_codeword import *


router = Router()


@router.message()
async def send_codeword_answer(message: Message):
    if message.text.lower() in LINKS_CODEWORD_DICT:
        await message.answer(text=LINKS_CODEWORD_DICT[message.text.lower()])

    elif message.text.lower() in VIDEO_CODEWORD_DICT:
        await message.answer(text='видео загружается, подождите...')
        await bot.send_video(chat_id=message.chat.id,
                             video=VIDEO_CODEWORD_DICT[message.text.lower()],
                             width=1080,height=1920)

    elif message.text.lower() in PICTURE_CODEWORD_DICT:
        await bot.send_photo(chat_id=message.chat.id,
                             photo=PICTURE_CODEWORD_DICT[message.text.lower()])

    elif message.text.lower() in FILE_CODEWORD_DICT:
        await bot.send_document(chat_id=message.chat.id,
                             document=FILE_CODEWORD_DICT[message.text.lower()])

    else:
        await message.answer('Такого кодового слова нет, возможно вы ошиблись')


