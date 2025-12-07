from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from keyboars import games_list
from utils import Userstate, Buttons, NEWS

news=Router()
@news.message(F.text==Buttons.news,Userstate.games)
async def my_games(message:Message, state:FSMContext):
    await message.answer(text="новости", reply_markup=games_list())
    await state.set_state(NEWS.games)
@news.message(NEWS.games)
async def my_games(message:Message, state:FSMContext):
    game=message.text
