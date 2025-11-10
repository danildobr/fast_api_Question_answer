from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class QuestionCreate(BaseModel):
    textquestions: str

class QuestionResponse(BaseModel):
    id: int 
    text_question: str
    created_at: datetime
    
    class Config:
        from_attributes = True
    
class QuestionDetailResponse(QuestionResponse):
    answers: List['AnswerResponse'] = []
    

class AnswerCreate(BaseModel):
    user_id: str
    text_answer: str
    
class AnswerResponse(BaseModel):
    id: int
    question_id: int
    user_id: str
    text_answer: str
    created_at: datetime

    class Config:
        from_attributes = True
        
class AnswerDetailResponse(AnswerResponse):
    question: QuestionResponse
    
# Обновляем аннотацию для избежания циклической зависимости    
QuestionDetailResponse.model_rebuild()