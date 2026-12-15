from aiogram import Router
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database.main_db import add_trial_lesson, add_lesson_details, get_all_applications

router_fsm_hm = Router()


class TrialLessonForm(StatesGroup):
    name = State()
    age = State()
    phone = State()
    course = State()


@router_fsm_hm.message(Command("form"))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Запись на пробное занятие!\nКак вас зовут?")
    await state.set_state(TrialLessonForm.name)


@router_fsm_hm.message(TrialLessonForm.name)
async def add_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Сколько вам лет? (введите число)")
    await state.set_state(TrialLessonForm.age)


@router_fsm_hm.message(TrialLessonForm.age)
async def add_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Пожалуйста, введите возраст цифрами (например, 18):")
        return

    await state.update_data(age=int(message.text))
    await message.answer("Введите ваш номер телефона для связи:")
    await state.set_state(TrialLessonForm.phone)


@router_fsm_hm.message(TrialLessonForm.phone)
async def add_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await message.answer("Какое направление вас интересует? (например, Python)")
    await state.set_state(TrialLessonForm.course)


@router_fsm_hm.message(TrialLessonForm.course)
async def add_course(message: Message, state: FSMContext):
    await state.update_data(course=message.text)
    data = await state.get_data()

    lesson_id = await add_trial_lesson(
        name=data["name"],
        age=data["age"],
    )

    await add_lesson_details(
        lesson_id=lesson_id,
        phone=data["phone"],
        course=data["course"],
    )

    await message.answer(
        f"Заявка №{lesson_id} оформлена и сохранена!\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Телефон: {data['phone']}\n"
        f"Направление: {data['course']}"
    )

    await state.clear()


@router_fsm_hm.message(Command("list"))
async def show_applications_list(message: Message):
    applications = await get_all_applications()

    if not applications:
        await message.answer("Список заявок пока пуст.")
        return

    for app in applications:
        lesson_id, name, age, phone, course = app
        delete_kb = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="🗑 Удалить", callback_data=f"delete:{lesson_id}")]
            ]
        )
        await message.answer(
            f"Заявка №{lesson_id}\n"
            f"Имя: {name}\n"
            f"Возраст: {age}\n"
            f"Телефон: {phone}\n"
            f"Направление: {course}",
            reply_markup=delete_kb
        )
