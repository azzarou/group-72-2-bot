from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='/start'), KeyboardButton(text='/mem')]
    ],
    resize_keyboard=True
)


menu_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Мем', callback_data='mem')]
    ]
)


confirm_delete_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text='✅ Да, удалить', callback_data='confirm_delete_yes'),
            InlineKeyboardButton(text='❌ Отмена', callback_data='confirm_delete_no')
        ]
    ]
)
