from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import NoResultFound
from typing import List, AsyncGenerator

from app_core.models import init_orm, close_orm, Question, Answer
from app_core.schemas import QuestionCreate, QuestionResponse, QuestionDetailResponse, AnswerCreate, AnswerResponse
from app_core.dependency import SessionDependency

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # Startup
    await init_orm()
    yield
    # Shutdown
    await close_orm()
    
app = FastAPI(
    title="Тестовое задание",
    description="API-сервис для вопросов и ответов",
    )


@app.get("/questions/", response_model=List[QuestionResponse])
async def get_questions(db: SessionDependency):
    '''список всех вопросов'''
    result = await db.execute(select(Question))
    questions = result.scalars().all()
    return questions


@app.post("/questions/", response_model=QuestionResponse)
async def create_question(question: QuestionCreate, db: SessionDependency):
    '''создать новый вопрос'''
    db_question = Question(text_question=question.text_question)
    db.add(db_question)
    await db.commit()
    await db.refresh(db_question)
    return db_question


@app.get("/questions/{question_id}", response_model=QuestionDetailResponse)
async def get_question_with_answers(question_id: int, db: SessionDependency):
    '''получить вопрос и все ответы на него'''
    result = await db.execute(
        select(Question)
        .filter(Question.id == question_id)
    )
    try:
        question = result.scalar_one()
    except NoResultFound:
        raise HTTPException(status_code=404, detail="Question not found")
    
    # Загружаем ответы для этого вопроса
    answers_result = await db.execute(
        select(Answer)
        .filter(Answer.question_id == question_id)
    )
    question.answers = answers_result.scalars().all()
    return question


@app.delete("/questions/{question_id}")
async def delete_question(question_id: int, db: SessionDependency):
    '''удалить вопрос (вместе с ответами)'''
    question = await db.get(Question, question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    await db.delete(question)  # Каскадное удаление сработает автоматически
    await db.commit()
    return {"message": "Question deleted successfully"}


@app.post("/questions/{question_id}/answers/", response_model=AnswerResponse)
async def create_answer(question_id: int, answer: AnswerCreate, db: SessionDependency):
    '''добавить ответ к вопросу'''
    # Проверяем существование вопроса
    question = await db.get(Question, question_id)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    db_answer = Answer(
        question_id=question_id,
        user_id=answer.user_id,
        text_answer=answer.text_answer
    )
    db.add(db_answer)
    await db.commit()
    await db.refresh(db_answer)
    return db_answer


@app.get("/answers/{answer_id}", response_model=AnswerResponse)
async def get_answer(answer_id: int, db: SessionDependency):
    '''получить конкретный ответ'''
    answer = await db.get(Answer, answer_id)
    if not answer:
        raise HTTPException(status_code=404, detail="Answer not found")
    return answer


@app.delete("/answers/{answer_id}")
async def delete_answer(answer_id: int, db: SessionDependency):
    '''удалить ответ'''
    answer = await db.get(Answer, answer_id)
    if not answer:
        raise HTTPException(status_code=404, detail="Answer not found")
    
    await db.delete(answer)
    await db.commit()
    return {"message": "Answer deleted successfully"}
