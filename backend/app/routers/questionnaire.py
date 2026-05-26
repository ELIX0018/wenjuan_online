from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_current_user
from ..models.user import User
from ..models.questionnaire import Questionnaire, Question, Option
from ..models.response import Response
from ..schemas.questionnaire import (
    QuestionnaireCreate,
    QuestionnaireUpdate,
    QuestionnaireListItem,
    QuestionnaireDetail,
)

router = APIRouter(prefix="/api/questionnaires", tags=["questionnaires"])


@router.get("", response_model=List[QuestionnaireListItem])
def list_questionnaires(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaires = (
        db.query(Questionnaire)
        .filter(Questionnaire.user_id == current_user.id)
        .order_by(Questionnaire.created_at.desc())
        .all()
    )
    result = []
    for q in questionnaires:
        count = db.query(Response).filter(Response.questionnaire_id == q.id).count()
        item = QuestionnaireListItem(
            id=q.id,
            share_code=q.share_code,
            title=q.title,
            status=q.status,
            deadline=q.deadline,
            response_count=count,
            created_at=q.created_at,
        )
        result.append(item)
    return result


@router.post("", response_model=QuestionnaireDetail, status_code=status.HTTP_201_CREATED)
def create_questionnaire(
    data: QuestionnaireCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = Questionnaire(
        title=data.title,
        description=data.description,
        deadline=data.deadline,
        user_id=current_user.id,
    )
    db.add(questionnaire)
    db.flush()

    for q_data in data.questions:
        question = Question(
            questionnaire_id=questionnaire.id,
            type=q_data.type,
            title=q_data.title,
            required=q_data.required,
            order=q_data.order,
        )
        db.add(question)
        db.flush()

        for opt_data in q_data.options:
            option = Option(
                question_id=question.id,
                content=opt_data.content,
                order=opt_data.order,
            )
            db.add(option)

    db.commit()
    db.refresh(questionnaire)
    return questionnaire


@router.get("/{questionnaire_id}", response_model=QuestionnaireDetail)
def get_questionnaire(
    questionnaire_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.id == questionnaire_id).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")
    if questionnaire.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return questionnaire


@router.put("/{questionnaire_id}", response_model=QuestionnaireDetail)
def update_questionnaire(
    questionnaire_id: int,
    data: QuestionnaireUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.id == questionnaire_id).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")
    if questionnaire.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    if data.title is not None:
        questionnaire.title = data.title
    if data.description is not None:
        questionnaire.description = data.description
    if data.deadline is not None:
        questionnaire.deadline = data.deadline

    if data.questions is not None:
        has_responses = db.query(Response).filter(Response.questionnaire_id == questionnaire_id).count() > 0
        if has_responses:
            raise HTTPException(status_code=400, detail="Cannot modify questions after responses have been collected")

        db.query(Option).filter(
            Option.question_id.in_(
                db.query(Question.id).filter(Question.questionnaire_id == questionnaire_id)
            )
        ).delete(synchronize_session=False)
        db.query(Question).filter(Question.questionnaire_id == questionnaire_id).delete(synchronize_session=False)

        for q_data in data.questions:
            question = Question(
                questionnaire_id=questionnaire.id,
                type=q_data.type,
                title=q_data.title,
                required=q_data.required,
                order=q_data.order,
            )
            db.add(question)
            db.flush()

            for opt_data in q_data.options:
                option = Option(
                    question_id=question.id,
                    content=opt_data.content,
                    order=opt_data.order,
                )
                db.add(option)

    db.commit()
    db.refresh(questionnaire)
    return questionnaire


@router.delete("/{questionnaire_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_questionnaire(
    questionnaire_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.id == questionnaire_id).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")
    if questionnaire.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    db.delete(questionnaire)
    db.commit()


@router.post("/{questionnaire_id}/stop")
def stop_questionnaire(
    questionnaire_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.id == questionnaire_id).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")
    if questionnaire.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    questionnaire.status = "stopped"
    db.commit()
    return {"message": "Questionnaire stopped"}


@router.post("/{questionnaire_id}/activate")
def activate_questionnaire(
    questionnaire_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questionnaire = db.query(Questionnaire).filter(Questionnaire.id == questionnaire_id).first()
    if not questionnaire:
        raise HTTPException(status_code=404, detail="Questionnaire not found")
    if questionnaire.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    questionnaire.status = "active"
    db.commit()
    return {"message": "Questionnaire activated"}
