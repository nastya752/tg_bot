class Buttons:
    cs="cs 2 👍"
    minecraft="minecraft 😁"
    dota="dota 2 😊"
    a_game="add game"
    yes="yes"
    no="no"
    more="more games"
    news="news"


from aiogram.fsm.state import State, StatesGroup

class Userstate (StatesGroup):
    games=State()
    dog=State()
class gamesstate(StatesGroup):
    game_description=State()
    game_name=State()
    game_url=State()
    game_photo=State()
    confirm=State()

class Nastya(StatesGroup):
    first = State()
    second = State()
    third = State()

class NEWS(StatesGroup):
    games = State()
    info = State()

class admin(StatesGroup):
    mine = State()
    add_news = State()
    game_name_news = State()
    text_news=State()


from ai import wer