
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.Actions.leaderboard.FetchLeaderboardAction import FetchLeaderboardAction
from app.core.database import get_db
from app.core.redis import get_redis
from app.DTOs.ScoreDTO import LeaderboardEntry
from app.Storage.LeaderboardRepository import LeaderboardRepository
from app.Storage.PlayerRepository import PlayerRepository

router = APIRouter(prefix="/leaderboard", tags=["Leaderboard"])


@router.get("/", response_model=list[LeaderboardEntry])
def get_leaderboard(limit: int = 10, db: Session = Depends(get_db)):
    return FetchLeaderboardAction(
        LeaderboardRepository(get_redis()),
        PlayerRepository(db),
    ).execute(limit)
