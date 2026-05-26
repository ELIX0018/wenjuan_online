from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class OptionCreate(BaseModel):
    content: str
    order: int


class OptionResponse(BaseModel):
    id: int
    content: str
    order: int

    class Config:
        from_attributes = True


class QuestionCreate(BaseModel):
    type: str
    title: str
    required: bool = True
    order: int
    options: list[OptionCreate] = []


class QuestionResponse(BaseModel):
    id: int
    type: str
    title: str
    required: bool
    order: int
    options: list[OptionResponse] = []

    class Config:
        from_attributes = True


class QuestionnaireCreate(BaseModel):
    title: str
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    questions: list[QuestionCreate]


class QuestionnaireUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    questions: Optional[list[QuestionCreate]] = None


class QuestionnaireListItem(BaseModel):
    id: int
    share_code: str
    title: str
    status: str
    deadline: Optional[datetime]
    response_count: int = 0
    created_at: datetime

    class Config:
        from_attributes = True


class QuestionnaireDetail(BaseModel):
    id: int
    share_code: str
    title: str
    description: Optional[str]
    status: str
    deadline: Optional[datetime]
    created_at: datetime
    updated_at: Optional[datetime]
    questions: list[QuestionResponse] = []

    class Config:
        from_attributes = True
