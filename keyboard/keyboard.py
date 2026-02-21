from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import ADMIN_URL

start_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🛍 Мои последние покупки", callback_data="latest_purchases")],
    [InlineKeyboardButton(text="⭐ Мой рейтинг", callback_data="my_rating")],
    [InlineKeyboardButton(text="📞 Связаться с поддержкой", callback_data="contact_support")],
])

rating = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="1 ⭐️", callback_data="rating_1"),
     InlineKeyboardButton(text="2 ⭐️", callback_data="rating_2"),
     InlineKeyboardButton(text="3 ⭐️", callback_data="rating_3"),
     InlineKeyboardButton(text="4 ⭐️", callback_data="rating_4"),
     InlineKeyboardButton(text="5 ⭐️ ️", callback_data="rating_5")],
])

skip = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Пропустить", callback_data="skip")]
])

back = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Назад", callback_data="back")]
])

contact_support = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Написать админу", url=ADMIN_URL)],
    [InlineKeyboardButton(text="Назад", callback_data="back")]
])