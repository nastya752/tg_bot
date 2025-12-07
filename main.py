import asyncio
import logging
import sys
import json
from pickletools import markobject

from ai import wer
from data_base.engine import AsyncSessionLocal
from data_base.models import User
from data_base.queries import add_user, get_user, get_games
from keyboars import zx, games, games_more, news
from os import getenv

from aiogram import Bot, Dispatcher, html,F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, FSInputFile
from aiogram.fsm.context import FSMContext

from news import news as news_router
from utils import Buttons, Userstate, gamesstate, Nastya, admin
from handlers.games import games_Router

# Bot token can be obtained via https://t.me/BotFather
TOKEN = "8354613172:AAFzBmSTH-e6x_4IeXYfhB1JnTpSZMii3ug"

# All handlers should be attached to the Router (or Dispatcher)

dp = Dispatcher()
dp.include_routers(games_Router, news_router)

@dp.message(CommandStart())
async def command_start_handler(message: Message, state:FSMContext) -> None:
    await message.answer(f"Hello, {html.bold(message.from_user.full_name)}!")
    await message.answer("Welcome", reply_markup=zx())
    await state.set_state(Userstate.games)

    # with open('file.json', 'r', encoding='utf-8') as f:
    #     data = json.load(f)
    #     print(data)
    async with AsyncSessionLocal() as session:
        user= await get_user(session=session, telegram_id=message.from_user.id)
        if not user:
            newuser=User(name=message.from_user.first_name,age=14, location="Poland", telegram_id=message.from_user.id)
            await add_user(session=session, user=newuser)


@dp.message(F.text=="my games",Userstate.games)
async def my_games(message:Message, state:FSMContext):
    await message.answer(text="cs go, dota 2, minecraft", reply_markup=games())
    await state.set_state(Userstate.dog)

@dp.message(F.text==Buttons.a_game, Userstate.dog)
async def aio(message,state:FSMContext):
    await message.answer("введите название новой игры")
    await state.set_state(gamesstate.game_name)
###Второе дз

@dp.message(Userstate.dog,F.text=="меню")
async def asd(message:Message, state:FSMContext):
    await message.answer(text="cs go, dota 2, minecraft", reply_markup=games())
    await state.set_state(Userstate.dog)
@dp.message(Userstate.dog,F.text==Buttons.more)
async def more(message:Message, state:FSMContext):
    # with open("file.json","r",encoding='utf-8') as file:
    #     data=json.load(file)
    #     # if not "minecraft","cs2","dota":
    #     #     print(data)
    #     qtw=[]
    #     for i in data.keys():
    #         if i !="cs2" and i != "minecraft" and i != "dota":
    #             qtw.append(i)
    #     print(qtw)
    # await message.answer(text="новые игры", reply_markup=games_more(qtw))
    #     #reply_markup = games_more(список игр)
    async with AsyncSessionLocal() as session:
        games= await get_games(session=session)
        qtw=[]
        for game in games:
            qtw.append(game.game_name)
        await message.answer(text="новые игры", reply_markup=games_more(qtw))
@dp.message(Userstate.dog)
async def cs(message:Message):
    if message.text==Buttons.cs:
        name = 'cs2'
    elif message.text == Buttons.minecraft:
        name="minecraft"
    elif message.text == Buttons.dota:
        name = "dota"
    else:
        name=message.text
    with open("file.json","r",encoding='utf-8') as file:
        data=json.load(file)
        info=data.get(name)
    if info:
        await message.answer_photo(photo=info.get("photo"), caption=info.get("description")+f"\n/<a href='{info.get("url")}'><b>страница для скачивания</b></a>")
    else:
        await message.answer(text="такой игры нет")


# @dp.message(F.text==Buttons.cs, Userstate.dog)
# async def cs(message:Message):
#     with open("file.json","r",encoding='utf-8') as file:
#         data=json.load(file)
#         info=data.get("cs2")
#     await message.answer_photo(photo=info.get("photo"), caption=info.get("description")+f"\n/<a href='{info.get("url")}'><b>страница для скачивания</b></a>")
#
# @dp.message(F.text==Buttons.minecraft, Userstate.dog)
# async def minecraft(message:Message):
#     with open("file.json","r",encoding='utf-8') as file:
#         data=json.load(file)
#         info = data.get("minecraft")
#     await message.answer_photo(photo=info.get("photo"), caption=info.get("description")+f"\n/<a href='{info.get("url")}'><b>страница для скачивания</b></a>")
#
# @dp.message(F.text==Buttons.dota, Userstate.dog)
# async def dota(message:Message):
#     with open("file.json","r",encoding='utf-8') as file:
#         data=json.load(file)
#         info = data.get("dota")
#     await message.answer_photo(photo=info.get("photo"), caption=info.get("description")+f"\n/<a href='{info.get("url")}'><b>страница для скачивания</b></a>")


@dp.message(F.sticker)
async def answer_emoji(message:Message):
    await message.answer("😊" ,reply_markup=zx())

@dp.message(F.photo)
async def answer_emoji(message:Message):
    await message.answer(message.photo[-1].file_id)

@dp.message(F.text=="cat")
async def echo(message:Message):
    await message.reply('ECHO BOT')

    @dp.message(F.text == "meow")
    async def echo(message: Message):
        await message.reply('ECHO BOT')

    @dp.message(F.GIF)
    async def answer_emoji(message: Message):
        await message.reply('ECHO BOT')
# --------------------------------------------------------------------------
@dp.message(F.text == "Nastya",Userstate.games)
async def echo(message: Message, state):
    await message.answer_photo(photo="AgACAgQAAxkBAAMXaJhSrifPhbLCUAm1MBDvL4bScJcAAsnMMRvy9chQtqBE2Ipm12QBAAMCAAN5AAM2BA")
    await state.set_state(Nastya.first)

@dp.message(F.text == "Nastya",Nastya.first)
async def age(message: Message, state):
    await message.answer(text="возраст 14")
    await state.set_state(Nastya.second)

@dp.message(Nastya.first)
async def name(message: Message, state):
    await message.answer(text="введите моё имя")

@dp.message(F.text == "Nastya",Nastya.second)
async def hobby(message: Message, state):
    await message.answer(text="видео игры")
    await state.set_state(Nastya.third)


@dp.message(Nastya.second)
async def name(message: Message, state):
    await message.answer(text="введите пожалуйста коректное имя")

@dp.message(Command("ai"))
async def ai(message: Message):
    az=wer(message.text)
    await message.answer(az)

@dp.message(Command("admin"))
async def ai(message: Message,state):
    await message.answer(text="выберите действие", reply_markup=news())
    await state.set_state(admin.mine)
@dp.message(admin.mine, F.text=="добавить новость")
async def ai(message: Message, state):
    await message.answer(text="выберите игру", reply_markup=None)
    async with AsyncSessionLocal() as session:
        games= await get_games(session)
        text = ""
    for game in games:
        text += game.game_name+"\n"
    await message.answer(text=text)
    await state.set_state(admin.add_news)

@dp.message(admin.add_news)



# ----------------------------------------------------------------------------


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    # And the run events dispatching
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())

