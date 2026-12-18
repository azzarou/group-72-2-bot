from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from database import main_db
from handlers.buttons import confirm_delete_kb

router_delete = Router()

class DeleteState(StatesGroup):
    confirm = State()

@router_delete.callback_query(F.data.startswith('delete:'))
async def ask_delete(call: CallbackQuery, state: FSMContext):
    article = call.data.split(':')[1]
    await state.update_data(article=article)
    await state.set_state(DeleteState.confirm)

    await call.message.answer(f'Вы уверены, что хотите удалить товар с артикулом {article}?', reply_markup=confirm_delete_kb)
    await call.answer()

@router_delete.callback_query(DeleteState.confirm, F.data == 'confirm_delete_yes')
async def yes_delete_handler(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    article = data['article']

    await main_db.delete_product(article)
    await state.clear()

    await call.message.answer(f'Товар с артикулом {article} удалён!')
    await call.answer()

@router_delete.callback_query(DeleteState.confirm, F.data == 'confirm_delete_no')
async def no_delete_handler(call: CallbackQuery, state: FSMContext):
    await state.clear()

    await call.message.answer('Удаление отменено.')
    await call.answer()
