import json

from aiogram import Router,F

from data_base.engine import AsyncSessionLocal
from data_base.models import Games
from data_base.queries import add_game
from keyboars import sd, games
from utils import Buttons, gamesstate, Userstate
from aiogram.fsm.context import FSMContext
games_Router=Router()


@games_Router.message(gamesstate.game_name)
async def name(message,state:FSMContext):
    name = message.text
    await message.answer("введите ссылку на игру")
    await state.update_data(game_name=name)
    await state.set_state(gamesstate.game_url)

@games_Router.message(gamesstate.game_url)
async def url(message,state:FSMContext):
    name = message.text
    if not name.startswith("https://"):
        await message.answer("введите валидную ссылку")
        return
    await state.update_data(game_url=name)
    await state.set_state(gamesstate.game_description)
    await message.answer("введите описание")
@games_Router.message(gamesstate.game_description)
async def photo_url(message,state:FSMContext):
    wq = message.text
    await state.update_data(game_description=wq)
    await state.set_state(gamesstate.game_photo)
    await message.answer("отправте ссылку фото")
@games_Router.message(gamesstate.game_photo)
async def wea_url(message,state:FSMContext):
    wed = message.text
    if not wed.startswith("https://"):
        await message.answer("введите валидную ссылку")
        return
    await state.update_data(game_photo=wed)
    await state.set_state(gamesstate.confirm)
    ds = await state.get_data()
    print(ds)
    # {'game_name': 'rvjk', 'game_url': 'rdtfygu', 'game_description': 'tfgy'}
    await message.answer(
        (f"информация о вашей игре\n"
         f"назывние игры: {ds["game_name"]}\n"
         f"ссылку на игру: {ds["game_url"]}\n" 
         f"описание игры: {ds["game_description"]}\n"
         f"вставте фото {ds["game_photo"]}")
        ,reply_markup= sd())
@games_Router.message(gamesstate.confirm, F.text==Buttons.no)
async def qwer(message, state):
    await message.answer("вы отменили добавление игры", reply_markup=games())
    await state.set_state(Userstate.dog)
@games_Router.message(gamesstate.confirm, F.text == Buttons.yes)
async def qwer(message, state):
    await message.answer("вы добавили игру", reply_markup=games())
    await state.set_state(Userstate.dog)
    ds = await state.get_data()
    new_game=Games(game_name=ds["game_name"],game_url=ds["game_url"],game_description=ds["game_description"],game_photo=ds["game_photo"], game_genre="game")
    async with AsyncSessionLocal() as session:
        await add_game(session=session, game=new_game)
    # with open('file.json', 'r', encoding='utf-8') as f:
    #     data = json.load(f)
    #     print(data)
    #     new_game={"photo": ds["game_photo"], "description":ds["game_description"],"url":ds["game_url"]}
    #     data[ds["game_name"]]=new_game
    # with open("file.json","w",encoding='utf-8') as file:
    #     json.dump(data, file, indent=4,ensure_ascii=False)



