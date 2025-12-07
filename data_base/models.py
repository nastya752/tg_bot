from datetime import datetime

from sqlalchemy.orm import relationship, Mapped, mapped_column, DeclarativeBase
from sqlalchemy import (
    Integer,
    String,
    ForeignKey,
    Boolean,
    DateTime,
    BigInteger,
    UniqueConstraint,
    Numeric, Text, func,
)
class Base(DeclarativeBase):
    pass
class User(Base):
    __tablename__ ="users"
    id: Mapped[int]=mapped_column(Integer, primary_key=True)
    name: Mapped[str]=mapped_column(String)
    age: Mapped[int]=mapped_column(Integer)
    location: Mapped[str]=mapped_column(String)
    telegram_id: Mapped[int]=mapped_column(BigInteger)
class Games(Base):
    __tablename__ = "games"
    game_id: Mapped[int]=mapped_column(Integer, primary_key=True)
    game_name:  Mapped[str]=mapped_column(String)
    game_description: Mapped[str]=mapped_column(Text)
    game_genre: Mapped[str]=mapped_column(String)
    game_url: Mapped[str]=mapped_column(String)
    game_photo: Mapped[str]=mapped_column(String, nullable=True)
class News(Base):
    __tablename__ = "news"
    id: Mapped[int]=mapped_column(Integer, primary_key=True)
    game_name: Mapped[str] = mapped_column(String)
    text: Mapped[str] = mapped_column(String)
    data: Mapped[datetime] = mapped_column(DateTime,default=func.now())





