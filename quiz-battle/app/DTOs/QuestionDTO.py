# app/DTOs/QuestionDTO.py
from typing import Literal
from pydantic import BaseModel


class CreateQuestionDTO(BaseModel):
    text: str
    category: str
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    choice_a: str
    choice_b: str
    choice_c: str
    choice_d: str
    correct_answer: Literal["A", "B", "C", "D"]


class QuestionResponse(BaseModel):
    id: str
    text: str
    category: str
    difficulty: str
    choice_a: str
    choice_b: str
    choice_c: str
    choice_d: str
    # correct_answer N'EST PAS exposé au joueur pendant la partie !

    model_config = {"from_attributes": True}
