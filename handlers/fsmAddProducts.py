from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


router_fsm = Router()

class AddProduct(StatesGroup):
    name = State()
    price = State()
    description = State()
    photo = State()


@router_fsm.message(Command("add_product"))
async def start_fsm(message: Message, state: FSMContext):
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

    data = await state.get_data()

    print(f"ID фото - {data['photo']}")

    await message.answer_photo(
        photo=data['photo'],
        caption=f"Название - {data['name']} \nЦена - {data['price']} \nОписание - {data['description']}"
    )

    await state.clear()