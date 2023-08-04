from aiogram import Dispatcher, Bot
from config_data.config import load_config

bot = Bot(load_config().tg_bot.token)
dp = Dispatcher()
admin_id = load_config().tg_bot.admin_id
password_for_table = load_config().tg_bot.password_for_table
