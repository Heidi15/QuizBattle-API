# app/Models/Question.py
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base


class Question(Base):
    __tablename__ = "questions"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    category: Mapped[str] = mapped_column(String, nullable=False)
    difficulty: Mapped[str] = mapped_column(String, default="medium")  # easy|medium|hard

    # 4 choix stockés séparément
    choice_a: Mapped[str] = mapped_column(String, nullable=False)
    choice_b: Mapped[str] = mapped_column(String, nullable=False)
    choice_c: Mapped[str] = mapped_column(String, nullable=False)
    choice_d: Mapped[str] = mapped_column(String, nullable=False)
    correct_answer: Mapped[str] = mapped_column(String, nullable=False)  # "A"|"B"|"C"|"D"
