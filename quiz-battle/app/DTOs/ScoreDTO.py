from pydantic import BaseModel


class ScoreResponse(BaseModel):
    player_id: str
    username: str
    points: int
    correct_answers: int
    wrong_answers: int

    model_config = {"from_attributes": True}


class LeaderboardEntry(BaseModel):
    rank: int
    username: str
    total_score: int
    games_played: int
    games_won: int
