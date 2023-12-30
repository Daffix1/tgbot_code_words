# from aiogram import Router, F
# from aiogram.types import Message
# from create_bot import bot
# from data_base.dictionary_file_for_cup import *
#
# router = Router()
#
# text_zaglushka_Russia = """Привет! К каждому месту мы подготовили мини-гайды 🗺️\n
# Внутри будут:
# • лучшее время для путешествия
# • местные блюда, которые стоит попробовать
# • топ лучших мест для туристов
# • советы от местных (это мы сделаем вместе с вами!)\n
# Для того, чтобы получить гайд, напиши название места. Напиши его так же, как оно написано на рисунке.\n
# Незабываемых путешествий! ✈️"""
#
# text_zaglushka_Happy = """Привет! К каждому заданию мы подготовили небольшие комментарии или подсказки.\n
# Чтобы их получить, отправь номер того задания, который ты собрался выполнять. Номер ты можешь узнать вот в этой картинке ☺️"""
#
# @router.message(F.text == 'счастье')
# async def happy(message: Message):
#     await message.answer(text=text_zaglushka_Happy)
#
# @router.message(F.text == 'Счастье')
# async def happy(message: Message):
#     await message.answer(text=text_zaglushka_Happy)
#
# @router.message(F.text == 'Россия')
# async def happy(message: Message):
#     await message.answer(text=text_zaglushka_Russia)
#
# @router.message()
# async def send_codeword_answer(message: Message):
#     # если кодовое слово в кружке счастья
#     if message.text.lower() in HAPPY_FILE:
#         await bot.send_document(chat_id=message.chat.id,
#                                     document=HAPPY_FILE[message.text.lower()])
#     elif message.text.lower() in RUSSIAN_PLACE_FILE:
#         await bot.send_document(chat_id=message.chat.id,
#                                 document=RUSSIAN_PLACE_FILE[message.text.lower()])