
import random
from sqlalchemy.orm import Session
from app.Models.Question import Question


class QuestionRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_by_category(self, category: str, limit: int) -> list[Question]:
        questions = (
            self.db.query(Question)
            .filter(Question.category == category)
            .all()
        )
        return random.sample(questions, min(limit, len(questions)))

    def find_by_id(self, question_id: str) -> Question | None:
        return self.db.query(Question).filter(Question.id == question_id).first()

    def save(self, question: Question) -> Question:
        self.db.add(question)
        self.db.commit()
        self.db.refresh(question)
        return question

    def delete(self, question: Question) -> None:
        self.db.delete(question)
        self.db.commit()
