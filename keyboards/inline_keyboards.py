from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

like_button = InlineKeyboardButton(
    text = 'Нравится 👍',
    callback_data = 'like'
)
dislike_button = InlineKeyboardButton(
    text = 'Не нравится 👎',
    callback_data = 'dislike'
)

kb_builder = InlineKeyboardBuilder()

like_dislike_keyboard = kb_builder.row(like_button, dislike_button).as_markup()