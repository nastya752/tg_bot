from aiogram.utils.keyboard import ReplyKeyboardBuilder

from utils import Buttons


def zx():
    kb=ReplyKeyboardBuilder()
    kb.button(text="Nastya")
    kb.button(text="my games")
    kb.button(text=Buttons.news)
    return kb.as_markup(resize_keyboard=True)
def games():
    kb = ReplyKeyboardBuilder()
    kb.button(text=Buttons.cs)
    kb.button(text=Buttons.dota)
    kb.button(text=Buttons.minecraft)
    kb.button(text=Buttons.more)
    kb.button(text=Buttons.a_game)
    return kb.as_markup(resize_keyboard=True)
def sd():
    kb = ReplyKeyboardBuilder()
    kb.button(text=Buttons.yes)
    kb.button(text=Buttons.no)
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)

def games_more(games):
    kb = ReplyKeyboardBuilder()
    for game in games:
        kb.button(text=game)


    kb.button(text="меню")
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)

def games_list():
    kb = ReplyKeyboardBuilder()
    kb.button(text="cs go")
    kb.button(text="dota")
    kb.button(text="minecraft")
    return kb.as_markup(resize_keyboard=True)

def news():
    kb = ReplyKeyboardBuilder()
    kb. button(text="добавить новость")
    return kb.as_markup(resize_keyboard=True)
