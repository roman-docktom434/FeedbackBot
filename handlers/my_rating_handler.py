from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from aiogram import Router, F

from mysql.db import select_user_avg_rating
import keyboard.keyboard as kb


router = Router()

@router.callback_query(F.data == "my_rating")
async def my_rating(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    start_handler_id = data.get("start_handler_id")
    user_id = callback.from_user.id

    try:
        await callback.bot.delete_message(chat_id=callback.message.chat.id, message_id=start_handler_id)
    except Exception:
        pass

    try:
        data_from_db = await select_user_avg_rating(user_id)
    except Exception:
        return

    total_purchases = data_from_db[0]
    user_avg = round(float(data_from_db[1]), 2)
    rating_id = await callback.message.answer(text=f"🌟 <b>Ваш профиль заказчика:</b>\n\n<b>Количество заказанных вещей:</b> {total_purchases or 0}\n<b>Средний рейтинг, оставленный Вами:</b> {user_avg or 0}",
                                  parse_mode="HTML",
                                  reply_markup=kb.back)
    await state.update_data(handler_id=rating_id.message_id)
    await callback.answer()