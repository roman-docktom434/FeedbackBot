from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery
from aiogram import F, Router

import keyboard.keyboard as kb


router = Router()

@router.callback_query(F.data == "contact_support")
async def contact_support(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    start_handler_id = data.get("start_handler_id")

    try:
        await callback.bot.delete_message(chat_id=callback.message.chat.id, message_id=start_handler_id)
    except Exception:
        pass

    contact_support_handler = await callback.message.answer(text=f"🆘 <b>Нужна помощь?</b>\nНаши менеджеры на связи ежедневно с 09:00 до 21:00\n\nНажмите на кнопку ниже, чтобы перейти в чат с оператором. Мы ответим в течение 10 минут!",
                                                            parse_mode="HTML",
                                                            reply_markup=kb.contact_support)
    await state.update_data(handler_id=contact_support_handler.message_id)
    await callback.answer()