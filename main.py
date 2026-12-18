from datetime import datetime
import random
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
import asyncio
import logging
from decouple import config
from database.main_db import create_table

from handlers.commands import router_commands
from handlers.fsm_add_products import router_fsm
from handlers.fsm_edit_products import router_fsm_edit
from handlers.fsm_registration_staff import router_staff
from handlers.fsmHM import router_fsm_hm
from handlers.delete_product import router_delete

token_bot = config("TOKEN_BOT").strip()

bot = Bot(token=token_bot)

router = Router()


@router.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел ?')


@router.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')


@router.message(Command('time'))
async def time_handler(message: Message):
    now = datetime.now().strftime('%d.%m.%Y %H:%M')
    await message.answer(f'Сейчас: {now}')


@router.message(Command('random'))
async def random_handler(message: Message):
    number = random.randint(1, 100)
    await message.answer(f'Твоё случайное число: {number}')


async def on_startup():
    await create_table()
    logging.info("База данных успешно подключена!")


@router.message(Command('menu'))
async def menu_handler(message: Message):
    await message.answer(
        "Все доступные команды бота:\n\n"
        "/start — запустить бота\n"
        "/menu — показать список всех команд\n"
        "/products — посмотреть товары\n"
        "/add_product — добавить товар\n"
        "/register_staff — регистрация персонала\n"
        "/form — записаться на пробное занятие\n"
        "/list — посмотреть все заявки\n"
        "/mem — получить мем\n"
        "/time — узнать текущее время\n"
        "/random — получить случайное число"
    )


async def main():
    dp = Dispatcher()
    dp.include_router(router=router)
    dp.include_router(router=router_commands)
    dp.include_router(router=router_fsm)
    dp.include_router(router=router_fsm_edit)
    dp.include_router(router=router_staff)
    dp.include_router(router=router_fsm_hm)
    dp.include_router(router=router_delete)
    dp.startup.register(on_startup)
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
