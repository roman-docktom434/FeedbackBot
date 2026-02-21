from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart
from aiogram import Router, F

from config import START_IMAGE
import keyboard.keyboard as kb


router = Router()

@router.message(CommandStart())
@router.callback_query(F.data == "back")
async def start_handler(event: Message | CallbackQuery, state: FSMContext):
    data = await state.get_data()
    handler_message_id = data.get("handler_id")

    if isinstance(event, CallbackQuery):
        if handler_message_id:
            try:
                await event.bot.delete_message(
                    chat_id=event.message.chat.id,
                    message_id=handler_message_id
                )
            except Exception as e:
                print(f"Ошибка удаления: {e}")

        username = event.from_user.username
        start_message = await event.message.answer_photo(
            photo=START_IMAGE,
            caption=f"Привет, {username if username else "друг"}!👋\n\n"
                    f"Я бот обратной связи. Я буду спрашивать твое мнение о покупках, "
                    f"чтобы мы становились лучше.\n\n"
                    f"Пока что ты можешь посмотреть свои активные заказы по кнопке ниже.",
            reply_markup=kb.start_keyboard
        )
    else:
        username = event.from_user.username
        start_message = await event.answer_photo(
            photo=START_IMAGE,
            caption=f"Привет, {username if username else "друг"}!👋\n\n"
                    f"Я бот обратной связи. Я буду спрашивать твое мнение о покупках, "
                    f"чтобы мы становились лучше.\n\n"
                    f"Пока что ты можешь посмотреть свои активные заказы по кнопке ниже.",
            reply_markup=kb.start_keyboard
        )
    await state.update_data(start_handler_id=start_message.message_id)







# @router.message(F.photo)
# async def get_photo_id(message: Message):
#     photo_id = message.photo[-1].file_id
#
#     await message.answer(f"ID этого фото:\n<code>{photo_id}</code>", parse_mode="HTML")
#     print(f"Получен ID фото: {photo_id}")