from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.Actions.game.CreateRoomAction import CreateRoomAction
from app.Actions.game.EndGameAction import EndGameAction
from app.Actions.game.JoinRoomAction import JoinRoomAction
from app.Actions.game.StartGameAction import StartGameAction
from app.Actions.game.SubmitAnswerAction import SubmitAnswerAction
from app.core.database import get_db
from app.core.redis import get_redis
from app.core.security import decode_token
from app.DTOs.GameDTO import CreateRoomDTO, GameRoomResponse, SubmitAnswerDTO
from app.DTOs.ScoreDTO import ScoreResponse
from app.Storage.GameRepository import GameRepository
from app.Storage.LeaderboardRepository import LeaderboardRepository
from app.Storage.PlayerRepository import PlayerRepository
from app.Storage.QuestionRepository import QuestionRepository

router = APIRouter(prefix="/game", tags=["Game"])
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_player_id(token: str = Depends(oauth2)) -> str:
    try:
        return decode_token(token)["sub"]
    except (ValueError, KeyError):
        raise HTTPException(status_code=401, detail="Non authentifié")


@router.post("/rooms", response_model=GameRoomResponse, status_code=201)
def create_room(
    dto: CreateRoomDTO,
    db: Session = Depends(get_db),
    player_id: str = Depends(get_player_id),
):
    try:
        return CreateRoomAction(GameRepository(db)).execute(dto, player_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/rooms", response_model=list[GameRoomResponse])
def list_rooms(db: Session = Depends(get_db), _: str = Depends(get_player_id)):
    return [GameRoomResponse.model_validate(r)
            for r in GameRepository(db).find_waiting_rooms()]


@router.post("/rooms/join", response_model=GameRoomResponse)
def join_room(
    code: str,
    db: Session = Depends(get_db),
    player_id: str = Depends(get_player_id),
):
    try:
        return JoinRoomAction(GameRepository(db)).execute(code, player_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/rooms/{room_id}/start")
def start_game(
    room_id: str,
    db: Session = Depends(get_db),
    player_id: str = Depends(get_player_id),
):
    try:
        return StartGameAction(GameRepository(db), QuestionRepository(db)).execute(
            room_id, player_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/rooms/{room_id}/answer")
def submit_answer(
    room_id: str,
    dto: SubmitAnswerDTO,
    db: Session = Depends(get_db),
    player_id: str = Depends(get_player_id),
):
    try:
        return SubmitAnswerAction(GameRepository(db)).execute(dto, player_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/rooms/{room_id}/end", response_model=list[ScoreResponse])
def end_game(
    room_id: str,
    db: Session = Depends(get_db),
    player_id: str = Depends(get_player_id),
):
    try:
        return EndGameAction(
            GameRepository(db),
            PlayerRepository(db),
            LeaderboardRepository(get_redis()),
        ).execute(room_id, player_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
