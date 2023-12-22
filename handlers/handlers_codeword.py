from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from create_bot import bot
from keyboards.inline_keyboards import like_dislike_keyboard
from data_base.dictionary_codeword import *
from data_base.description_for_material import *
from data_base.like_dislike_base import poll

router = Router()
stat = None

text_zaglushka_Russia = """Привет! Мы знаем, что ты наверняка сейчас весь в предновогодней суете, поэтому удели это время близким, а приключения пусть начнутся уже после Нового года! 🎄 \n
Сейчас мы заканчиваем составление полезных мини-гайдов по каждому месту из Кружки, чтобы сделать твои путешествия в 2024 году еще более классными! Гайды появятся в боте с 1 января, мы сообщим, как только можно будет их получить 💖 \n
С наступающим!"""

text_zaglushka_Happy = """Привет! Мы знаем, что ты наверняка сейчас весь в предновогодней суете, поэтому удели это время близким, а приключения пусть начнутся уже после Нового года! 🎄 \n
А мы сейчас готовим для тебя новогодний подарок! К каждому заданию из твоей Кружки Счастья мы составляем полезные подсказки для выполнения и добавляем наши комментарии 🙂\n
Мы сообщим, как только можно будет их получить 💖 \n
С наступающим!"""

@router.message(F.text == 'счастье')
async def happy(message: Message):
    await message.answer(text=text_zaglushka_Happy)

@router.message(F.text == 'Счастье')
async def happy(message: Message):
    await message.answer(text=text_zaglushka_Happy)

@router.message(F.text == 'Россия')
async def happy(message: Message):
    await message.answer(text=text_zaglushka_Russia)

@router.message()
async def send_codeword_answer(message: Message):
    global stat
    stat = message.text.lower()
    # если кодовое слово содержит ссылку
    if message.text.lower() in LINKS_CODEWORD_DICT:
        if links_description_dict[message.text.lower()] == ' ':
            await message.answer(text=LINKS_CODEWORD_DICT[message.text.lower()],
                                 reply_markup=like_dislike_keyboard)
        else:  # отправка текста
            await message.answer(text=links_description_dict[message.text.lower()])
            # отправка ссылки
            await message.answer(text=LINKS_CODEWORD_DICT[message.text.lower()],
                                 reply_markup=like_dislike_keyboard)

    # если кодовое слово содержит видео
    elif message.text.lower() in VIDEO_CODEWORD_DICT:
        if videos_description_dict[message.text.lower()] == ' ':
            # отправка текста
            await message.answer(text='Подождите немного, видео загружается 😊')
            # отправка видео
            await bot.send_video(chat_id=message.chat.id,
                                 video=VIDEO_CODEWORD_DICT[message.text.lower()],
                                 width=1080, height=1920,
                                 reply_markup=like_dislike_keyboard)
        else: # отправка текста
            await message.answer(text=videos_description_dict[message.text.lower()])
            await message.answer(text='Подождите немного, видео загружается 😊')
            # отправка ссылки
            await bot.send_video(chat_id=message.chat.id,
                                 video=VIDEO_CODEWORD_DICT[message.text.lower()],
                                 width=1080, height=1920,
                                 reply_markup=like_dislike_keyboard)

    # если кодовое слово содержит картинку
    elif message.text.lower() in PICTURE_CODEWORD_DICT:
        if pictures_description_dict[message.text.lower()] == ' ':
            await bot.send_photo(chat_id=message.chat.id,
                                 photo=PICTURE_CODEWORD_DICT[message.text.lower()],
                                 reply_markup=like_dislike_keyboard)
        else:
            # отправка текста
            await message.answer(text=pictures_description_dict[message.text.lower()])
            # отправка картинки
            await bot.send_photo(chat_id=message.chat.id,
                                 photo=PICTURE_CODEWORD_DICT[message.text.lower()],
                                 reply_markup=like_dislike_keyboard)

    # если кодовое слово содержит пдф или другой файл
    elif message.text.lower() in FILE_CODEWORD_DICT:
        if files_description_dict[message.text.lower()] == ' ':
            await bot.send_document(chat_id=message.chat.id,
                                    document=FILE_CODEWORD_DICT[message.text.lower()],
                                    reply_markup=like_dislike_keyboard)
        else:
            # отправка текста
            await message.answer(text=files_description_dict[message.text.lower()])
            # отправка файла
            await bot.send_document(chat_id=message.chat.id,
                                    document=FILE_CODEWORD_DICT[message.text.lower()],
                                    reply_markup=like_dislike_keyboard
                                    )
    # если кодовое слово это инструкция в которой не нужно голосование
    elif message.text.lower() in WITHOUT_VOTE_WORD_DICT:
        if without_vote_description_dict[message.text.lower()] == ' ':
            await message.answer(text=WITHOUT_VOTE_WORD_DICT[message.text.lower()])
        else:
            await message.answer(text=without_vote_description_dict[message.text.lower()])
            await message.answer(text=WITHOUT_VOTE_WORD_DICT[message.text.lower()])


    else:
        await message.answer('Такого кодового слова нет, возможно вы ошиблись')


@router.callback_query(F.data == 'like')
async def pressed_like_button(callback: CallbackQuery):
    poll[stat]['like'] += 1
    await callback.answer(text='Спасибо за отзыв ❤')
    await callback.message.answer(text='Спасибо за ваш отзыв!\nОн помогает '
                                       'делать наши задания еще лучше ❤️')
    await callback.message.delete_reply_markup()


@router.callback_query(F.data == 'dislike')
async def pressed_dislike_button(callback: CallbackQuery):
    poll[stat]['dislike'] += 1
    await callback.answer(text='Спасибо за отзыв ❤')
    await callback.message.answer(text='Спасибо за ваш отзыв!\nОн помогает '
                                       'делать наши задания еще лучше ❤️')
    await callback.message.delete_reply_markup()