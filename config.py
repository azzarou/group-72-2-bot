from aiogram import Bot, Dispatcher
from decouple import config

token_bot = config("TOKEN_BOT").strip()

bot = Bot(token=token_bot)

dp = Dispatcher()
staff_code = "1234"