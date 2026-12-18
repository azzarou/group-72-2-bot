from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from database import main_db
from config import staff_code
from aiogram.types import Message

router_staff = Router()

class RegisterStaff(StatesGroup):
    code = State()

@router_staff.message(Command('register_staff'))
async def start_register(message: Message, state: FSMContext):
    check = await main_db.is_staff_db(user_id=message.from_user.id)
    if check:
        await message.answer('Вы уже есть в БД!')
    else:
        await message.answer('Введите секретный код:')
        await state.set_state(RegisterStaff.code)

@router_staff.message(RegisterStaff.code)
async def check_code(message: Message, state: FSMContext):
    if message.text == staff_code:
        await main_db.add_staff_db(
            user_id=message.from_user.id,
            full_name=message.from_user.full_name
        )
        await message.answer('Вы успешно зарегистрированы как сотрудник!')
        await state.clear()
    else:
        await message.answer('Неверный код! Попробуйте ещё раз:')
