from aiogram.exceptions import TelegramForbiddenError, TelegramRetryAfter
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.storage.base import StorageKey
from aiogram.fsm.context import FSMContext
from aiogram import Router, F
import asyncio

from mysql.db import get_date, update_status_sent, update_status_completed, insert_feedback
from states.states import FeedbackStates
import keyboard.keyboard as kb


router = Router()

async def sent_feedback(bot, dp):
    try:
        pending_purchases = await get_date()
    except Exception:
        return

    for purchase in pending_purchases:
        id, user_id, item_name = purchase
        try:
            state_key = StorageKey(
                bot_id=bot.id,
                chat_id=user_id,
                user_id=user_id
            )
            state_ctx = FSMContext(storage=dp.storage, key=state_key)
            await state_ctx.update_data(purchase_id=id, item_name=item_name)
            await state_ctx.set_state(FeedbackStates.waiting_for_rating)

            await bot.send_message(user_id, text=f"<b>Оцените вашу покупку!</b> ⭐\n\nНам очень важно знать, понравился ли вам товар: {item_name.capitalize()}.\nПожалуйста, выберите количество звезд ниже — это займет всего секунду!", reply_markup=kb.rating, parse_mode="HTML")
            await update_status_sent(id)
            await asyncio.sleep(0.3)
        except TelegramForbiddenError:
            print("Пользователь заблокировал бота")

        except TelegramRetryAfter:
            print("Слишком быстрая отправка. Флуд")

        except Exception:
            print("Непредвиденная ошибка")

@router.callback_query(F.data.startswith("rating_"))
async def sent_feedback_text(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    data = await state.get_data()
    item_name = data.get("item_name")
    rating = int(callback.data.split("_")[1])
    if rating == 5:
        await callback.message.edit_text(
            text=f"<b>Вы нас очень порадовали!</b> 😍\n\nСпасибо за высшую оценку. Мы счастливы, что <b>{item_name.capitalize()}</b> пришелся вам по душе.\n\nНапишите буквально пару слов: что вам понравилось больше всего? Это очень поможет другим покупателям сделать выбор!",
            parse_mode="HTML",
            reply_markup=kb.skip)
    elif rating == 4:
        await callback.message.edit_text(
            text=f"<b>Большое спасибо за оценку!</b> 🙌\n\nМы рады, что вы остались довольны покупкой. Нам не хватило всего одного шага до идеала.\n\nПоделитесь, пожалуйста, что мы могли бы улучшить в товаре <b>{item_name.capitalize()}</b> или в нашем сервисе, чтобы в следующий раз заслужить от вас 5 звезд?",
            parse_mode="HTML",
            reply_markup=kb.skip)
    else:
        await callback.message.edit_text(
            text=f"<b>Приносим свои искренние извинения... </b> 😔\n\nНам очень жаль, что покупка <b>{item_name.capitalize()}</b> вас разочаровала. Мы хотим во всем разобраться и исправить ситуацию.\n\nПожалуйста, опишите подробно, что именно пошло не так? Ваш отзыв сразу попадет к руководству, и мы приложим все силы, чтобы решить проблему.",
            parse_mode="HTML",
            reply_markup=kb.skip)
    message_id = callback.message.message_id
    await state.update_data(rating=rating, message_id=message_id)
    await state.set_state(FeedbackStates.waiting_for_text)


@router.message(FeedbackStates.waiting_for_text)
async def sent_feedback_text(message: Message, state: FSMContext):
    await state.update_data(comment=message.text)
    data = await state.get_data()
    last_message_id = data.get("message_id")
    await message.bot.delete_message(chat_id=message.chat.id, message_id=last_message_id)
    await message.answer(text="<b>Принято!</b> Спасибо, что уделили время. Хорошего вам дня!", parse_mode="HTML")
    await insert_feedback(data)
    await update_status_completed(data["purchase_id"])
    await state.clear()

@router.callback_query(F.data == "skip")
async def skip_text(callback: CallbackQuery, state: FSMContext):
    await state.update_data(comment=None)
    data = await state.get_data()
    last_message_id = data.get("message_id")
    await callback.message.bot.delete_message(chat_id=callback.message.chat.id, message_id=last_message_id)
    await callback.answer()
    await callback.message.answer(text="<b>Принято!</b> Спасибо, что уделили время. Хорошего вам дня!", parse_mode="HTML")
    await insert_feedback(data)
    await state.clear()

