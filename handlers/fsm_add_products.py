from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import main_db

router_fsm = Router()


class AddProduct(StatesGroup):
    name = State()
    price = State()
    description = State()
    photo = State()
    category = State()
    product_id = State()


@router_fsm.message(Command("add_product"))
async def start_fsm(message: Message, state: FSMContext):
    check = await main_db.is_staff_db(user_id=message.from_user.id)
    if not check:
        await message.answer("У вас нет доступа для добавления товаров!")
        return

    await message.answer("Введите название товара:")
    await state.set_state(AddProduct.name)


@router_fsm.message(AddProduct.name)
async def add_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Введите цену товара:')
    await state.set_state(AddProduct.price)


@router_fsm.message(AddProduct.price)
async def add_price(message: Message, state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer("Введите описание товара:")
    await state.set_state(AddProduct.description)


@router_fsm.message(AddProduct.description)
async def add_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await message.answer("Отправьте фото товара")
    await state.set_state(AddProduct.photo)


@router_fsm.message(AddProduct.photo)
async def add_photo(message: Message, state: FSMContext):
    await state.update_data(photo=message.photo[-1].file_id)
    await message.answer('Введите категорию товара:')
    await state.set_state(AddProduct.category)


@router_fsm.message(AddProduct.category)
async def add_category(message: Message, state: FSMContext):
    await state.update_data(category=message.text)
    await message.answer("Создайте артикул для товара:")
    await state.set_state(AddProduct.product_id)


@router_fsm.message(AddProduct.product_id)
async def add_product_id(message: Message, state: FSMContext):
    await state.update_data(product_id=message.text)
    data = await state.get_data()

    await message.answer_photo(
        photo=data['photo'],
        caption=f"Название - {data['name']} \nЦена - {data['price']} \nОписание - {data['description']} \nКатегория - {data['category']} \nАртикул - {data['product_id']}"
    )

    await main_db.add_product_db(
        name=data['name'],
        price=data['price'],
        description=data['description'],
        photo=data['photo'],
        category=data['category'],
        product_id=data['product_id']
    )

    await state.clear()
