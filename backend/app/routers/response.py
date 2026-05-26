from datetime import datetime, date

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_current_user
from ..models.user import User
from ..models.questionnaire import Questionnaire, Question
from ..models.response import Response, Answer
from ..schemas.questionnaire import QuestionnaireDetail
from ..schemas.response import (
    ResponseSubmit,
    ResponseDetail,
    ResponseStats,
    ResponseListItem,
)

router = APIRouter(tags=["responses"])


@router.get("/api/public/questionnaires/{share_code}", response_model=QuestionnaireDetail)
def get_public_questionnaire(share_code: str, db: Session = Depends(get_db)):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.share_code == share_code).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")

    if questionnaire.deadline and questionnaire.deadline < datetime.utcnow():
        questionnaire.status = "stopped"
        db.commit()

    if questionnaire.status != "active":
        raise HTTPException(status_code=403, detail="This questionnaire is no longer accepting responses")

    return questionnaire


@router.post("/api/public/questionnaires/{share_code}/submit", status_code=201)
def submit_response(
    share_code: str,
    data: ResponseSubmit,
    request: Request,
    db: Session = Depends(get_db),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.share_code == share_code).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")

    if questionnaire.deadline and questionnaire.deadline < datetime.utcnow():
        questionnaire.status = "stopped"
        db.commit()

    if questionnaire.status != "active":
        raise HTTPException(status_code=403, detail="This questionnaire is no longer accepting responses")

    questions = db.query(Question).filter(Question.questionnaire_id == questionnaire.id).all()
    question_map = {q.id: q for q in questions}

    for q in questions:
        if q.required:
            answer = next((a for a in data.answers if a.question_id == q.id), None)
            if not answer or not answer.content.strip():
                raise HTTPException(
                    status_code=400,
                    detail=f"Question '{q.title}' is required",
                )

    client_ip = request.client.host if request.client else None
    response = Response(
        questionnaire_id=questionnaire.id,
        ip_address=client_ip,
    )
    db.add(response)
    db.flush()

    for answer_data in data.answers:
        if answer_data.question_id not in question_map:
            continue
        answer = Answer(
            response_id=response.id,
            question_id=answer_data.question_id,
            content=answer_data.content,
        )
        db.add(answer)

    db.commit()
    return {"message": "Response submitted successfully", "response_id": response.id}


@router.get("/api/questionnaires/{questionnaire_id}/responses", response_model=ResponseStats)
def list_responses(
    questionnaire_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.id == questionnaire_id).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")
    if questionnaire.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    responses = (
        db.query(Response)
        .filter(Response.questionnaire_id == questionnaire_id)
        .order_by(Response.submitted_at.desc())
        .all()
    )

    total = len(responses)
    today = date.today()
    today_count = sum(1 for r in responses if r.submitted_at.date() == today)

    return ResponseStats(
        total=total,
        today_count=today_count,
        responses=[ResponseListItem.model_validate(r) for r in responses],
    )


@router.get("/api/questionnaires/{questionnaire_id}/responses/{response_id}", response_model=ResponseDetail)
def get_response_detail(
    questionnaire_id: int,
    response_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.id == questionnaire_id).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")
    if questionnaire.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    response = (
        db.query(Response)
        .filter(Response.id == response_id, Response.questionnaire_id == questionnaire_id)
        .first()
    )
    if not response:
        raise HTTPException(status_code=404, detail="Response not found")

    return response
