
import uuid
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.DTOs.QuestionDTO import CreateQuestionDTO, QuestionResponse
from app.Models.Question import Question
from app.Storage.QuestionRepository import QuestionRepository

router = APIRouter(prefix="/questions", tags=["Questions"])


@router.post("/", response_model=QuestionResponse, status_code=201)
def add_question(dto: CreateQuestionDTO, db: Session = Depends(get_db)):
    q = Question(id=str(uuid.uuid4()), **dto.model_dump())
    saved = QuestionRepository(db).save(q)
    return QuestionResponse.model_validate(saved)


@router.get("/", response_model=list[QuestionResponse])
def list_questions(category: str | None = None, db: Session = Depends(get_db)):
    repo = QuestionRepository(db)
    if category:
        return [QuestionResponse.model_validate(q)
                for q in repo.find_by_category(category, limit=100)]
    return []


@router.delete("/{question_id}", status_code=204)
def delete_question(question_id: str, db: Session = Depends(get_db)):
    repo = QuestionRepository(db)
    q = repo.find_by_id(question_id)
    if not q:
        raise HTTPException(status_code=404, detail="Question introuvable")
    repo.delete(q)
