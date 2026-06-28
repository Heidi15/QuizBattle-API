# app/DTOs/PlayerDTO.py
from pydantic import BaseModel, EmailStr


class RegisterDTO(BaseModel):
    username: str
    email: EmailStr
    password: str


class LoginDTO(BaseModel):
    username: str  # OAuth2
    password: str


class PlayerResponse(BaseModel):
    id: str
    username: str
    email: str
    total_score: int
    games_played: int
    games_won: int

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
