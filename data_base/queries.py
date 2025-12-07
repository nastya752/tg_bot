from sqlalchemy import select

from data_base.models import User, Games


async def add_user(session,user):
    session.add(user)
    await session.commit()
async def add_game(session,game):
    session.add(game)
    await session.commit()
async def get_user(session, telegram_id):
    aqw=select(User).where(User.telegram_id==telegram_id)
    result= await session.execute(aqw)
    return result.scalar_one_or_none()
async def get_games(session):
    aqw=select(Games)
    result= await session.execute(aqw)
    return result.scalars().all()
async def add_news(session, news):
    session.add(news)
    await session.commit()


