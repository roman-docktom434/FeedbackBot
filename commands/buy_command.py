from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from aiogram.types import Message
from aiogram import Router

from mysql.db import insert_table_purchases


router = Router()

# Имитация покупки
@router.message(Command('buy'))
async def test_buy(message: Message, state: FSMContext):
    raw_text = message.text
    item_name = raw_text.replace("/buy", "").strip()
    await message.answer(text=f"Покупка \"{item_name}\" успешно совершена!")
    data = await state.update_data(user_id=message.from_user.id, item_name=item_name, status="PENDING")
    await insert_table_purchases(data)