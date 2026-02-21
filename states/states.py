from aiogram.fsm.state import StatesGroup, State


class FeedbackStates(StatesGroup):
    waiting_for_text = State()
    waiting_for_rating = State()