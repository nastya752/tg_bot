import asyncio

from data_base.engine import create_db, AsyncSessionLocal
from data_base.models import User
from data_base.queries import add_user


# asyncio.run(create_db())
async def main():
    await create_db()
    async with AsyncSessionLocal() as session:
        newuser=User(name="Nastya",age=14, location="Poland", telegram_id=123)
        await add_user(session=session, user=newuser)


asyncio.run(main())