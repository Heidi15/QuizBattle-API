# app/DTOs/GameDTO.py
from typing import Literal
from pydantic import BaseModel
from app.Models.GameRoom import RoomStatus


class CreateRoomDTO(BaseModel):
    category: str
    max_players: int = 4
    num_questions: int = 10


class JoinRoomDTO(BaseModel):
    code: str


class SubmitAnswerDTO(BaseModel):
    room_id: str
    question_id: str
    answer: Literal["A", "B", "C", "D"]
    elapsed_seconds: float  # temps mis pour répondre (pour bonus)


class GameRoomResponse(BaseModel):
    id: str
    code: str
    category: str
    max_players: int
    num_questions: int
    status: RoomStatus

    model_config = {"from_attributes": True}
