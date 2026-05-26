from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AnswerSubmit(BaseModel):
    question_id: int
    content: str


class ResponseSubmit(BaseModel):
    answers: list[AnswerSubmit]


class AnswerResponse(BaseModel):
    id: int
    question_id: int
    content: str

    class Config:
        from_attributes = True


class ResponseListItem(BaseModel):
    id: int
    submitted_at: datetime
    ip_address: Optional[str]

    class Config:
        from_attributes = True


class ResponseDetail(BaseModel):
    id: int
    submitted_at: datetime
    ip_address: Optional[str]
    answers: list[AnswerResponse] = []

    class Config:
        from_attributes = True


class ResponseStats(BaseModel):
    total: int
    today_count: int
    responses: list[ResponseListItem]
