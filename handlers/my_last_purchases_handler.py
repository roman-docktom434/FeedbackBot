from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from aiogram import F, Router

from mysql.db import get_items
import keyboard.keyboard as kb


router = Router()

@router.callback_query(F.data == "latest_purchases")
async def show_latest_purchases(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    start_handler_id = data.get("start_handler_id")
    user_id = callback.from_user.id

    try:
        await callback.bot.delete_message(chat_id=callback.message.chat.id, message_id=start_handler_id)
    except Exception:
        pass

    try:
        items_from_db = await get_items(user_id)
    except Exception:
        return

    full_text = "🛍 <b>Ваши 3 последние покупки</b>: \n\n"
    number = 1

    if items_from_db:
        for item in items_from_db:
            full_text += f"{number}. {item[0].capitalize()}\n"
            number += 1

        purchases_id = await callback.message.answer(text=full_text,
                                  parse_mode="HTML",
                                  reply_markup=kb.back)
    else:
        purchases_id = await callback.message.answer(text="У Вас остутствуют покупки",
                                                     reply_markup=kb.back)
    await state.update_data(handler_id=purchases_id.message_id)
    await callback.answer()