from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from . import config
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import ForeignKey
from sqlalchemy import  DateTime, Integer, String, func
import datetime

engine = create_async_engine(config.PG_DSN)
Session = async_sessionmaker(bind=engine, expire_on_commit=False)


class Base(DeclarativeBase, AsyncAttrs):

    @property
    def id_dict(self):
        return {"id": self.id}
    
class Question(Base):
    __tablename__ = "question"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    text_question: Mapped[str] = mapped_column(String, index=True)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, server_default=func.now())
    
    @property
    def dict_question(self):
        return {
        "id": self.id,
        "text_question": self.text_question,
        "created_at": self.created_at.isoformat(),
        }


class Answer(Base):
    __tablename__ = "answer"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    question_id: Mapped[int] = mapped_column(ForeignKey('question.id', ondelete='CASCADE')) 
    user_id: Mapped[str] = mapped_column(String)
    text_answer: Mapped[str] = mapped_column(String, index=True)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime, server_default=func.now())

    @property
    def dict_answer(self):
        return {
            "id": self.id,
            "question_id": self.question_id,
            "user_id": self.user_id,
            "text_answer": self.text_answer,
            "created_at": self.created_at.isoformat(),
        }

async def init_orm():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def close_orm():
    await engine.dispose()
