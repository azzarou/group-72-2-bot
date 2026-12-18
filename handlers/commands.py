from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
from config import bot
from handlers import buttons
from database import main_db

router_commands = Router()

@router_commands.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел ?', reply_markup=buttons.main_buttons)

@router_commands.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')

@router_commands.message(Command('menu'))
async def menu_handler(message: Message):
    await message.answer(
        "Все доступные команды бота:\n\n"
        "/start — запустить бота\n"
        "/menu — показать список всех команд\n"
        "/products — посмотреть товары\n"
        "/add_product — добавить товар\n"
        "/register_staff — регистрация персонала\n"
        "/form — записаться на пробное занятие\n"
        "/list — посмотреть все заявки"
    )

@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')
    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')

@router_commands.callback_query(F.data == 'mem')
async def mem_inline(call: CallbackQuery):
    photo = FSInputFile('media/image.png')
    await call.message.answer_photo(photo=photo, caption='описание')
    await call.answer()

@router_commands.message(Command('products'))
async def get_products(message: Message):
    staff = await main_db.get_staff_list_db()
    staff_ids = [user_id for user_id, full_name in staff]

    products = await main_db.get_products_db()

    if not products:
        await message.answer("Список товаров пуст.")
        return

    for name, price, description, category, product_id, photo in products:
        if message.from_user.id in staff_ids:
            await message.answer_photo(
                photo=photo,
                caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}",
                reply_markup=buttons.product_actions(product_id=product_id)
            )
        else:
            await message.answer_photo(
                photo=photo,
                caption=f"Название - {name} \nЦена - {price} \nОписание - {description} \nКатегория - {category} \nАртикул - {product_id}"
            )

@router_commands.message(Command('staff_list'))
async def staff_list(message: Message):
    staff = await main_db.get_staff_list_db()
    staff_ids = [user_id for user_id, full_name in staff]

    if message.from_user.id in staff_ids:
        for user_id, full_name in staff:
            await message.answer(f'ФИО - {full_name} \nId - {user_id}')
    else:
        await message.answer('У вас нет доступов!')
