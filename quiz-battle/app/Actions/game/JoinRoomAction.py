# app/Actions/game/JoinRoomAction.py
import uuid
from app.DTOs.GameDTO import GameRoomResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.GameRoom import RoomStatus
from app.Models.Score import Score
from app.Storage.GameRepository import GameRepository


class JoinRoomAction:
    def __init__(self, repo: GameRepository):
        self.repo = repo

    def execute(self, code: str, player_id: str) -> GameRoomResponse:
        room = self.repo.find_by_code(code)
        if not room:
            raise ValueError("Salle introuvable")
        if room.status != RoomStatus.WAITING:
            raise ValueError("La partie a déjà commencé")

        existing = self.repo.find_player_score_in_room(room.id, player_id)
        if existing:
            raise ValueError("Vous êtes déjà dans cette salle")

        current_players = len(self.repo.find_scores_for_room(room.id))
        if current_players >= room.max_players:
            raise ValueError("La salle est pleine")

        score = Score(
            id=str(uuid.uuid4()),
            player_id=player_id,
            room_id=room.id,
        )
        self.repo.save_score(score)
        bus.emit(GameEvents.PLAYER_JOINED, {"room": room.code, "player": player_id})
        return GameRoomResponse.model_validate(room)
