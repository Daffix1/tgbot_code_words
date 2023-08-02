from aiogram import Router
from aiogram.types import Message
from create_bot import bot
from handlers.dictionary_codeword import *
from material.description_for_material import *


router = Router()


@router.message()
async def send_codeword_answer(message: Message):
    # если кодовое слово содержит ссылку
    if message.text.lower() in LINKS_CODEWORD_DICT:
        if links_description_dict[message.text.lower()] == ' ':
            await message.answer(text=LINKS_CODEWORD_DICT[message.text.lower()])
        else:# отправка текста
            await message.answer(text=links_description_dict[message.text.lower()])
            # отправка ссылки
            await message.answer(text=LINKS_CODEWORD_DICT[message.text.lower()])

    # если кодовое слово содержит видео
    elif message.text.lower() in VIDEO_CODEWORD_DICT:

        # отправка текста
        await message.answer(text='Подождите немного, видео загружается 😊')
        # отправка видео
        await bot.send_video(chat_id=message.chat.id,
                            video=VIDEO_CODEWORD_DICT[message.text.lower()],
                            width=1080,height=1920)

    # если кодовое слово содержит картинку
    elif message.text.lower() in PICTURE_CODEWORD_DICT:
        if pictures_description_dict[message.text.lower()] == ' ':
            await bot.send_photo(chat_id=message.chat.id,
                                 photo=PICTURE_CODEWORD_DICT[message.text.lower()])
        else:
            # отправка текста
            await message.answer(text=pictures_description_dict[message.text.lower()])
            # отправка картинки
            await bot.send_photo(chat_id=message.chat.id,
                                 photo=PICTURE_CODEWORD_DICT[message.text.lower()])

    # если кодовое слово содержит пдф или другой файл
    elif message.text.lower() in FILE_CODEWORD_DICT:
        if files_description_dict[message.text.lower()] == ' ':
            await bot.send_document(chat_id=message.chat.id,
                                    document=FILE_CODEWORD_DICT[message.text.lower()])
        else:
            # отправка текста
            await message.answer(text=files_description_dict[message.text.lower()])
            # отправка файла
            await bot.send_document(chat_id=message.chat.id,
                                    document=FILE_CODEWORD_DICT[message.text.lower()])

    else:
        await message.answer('Такого кодового слова нет, возможно вы ошиблись')


