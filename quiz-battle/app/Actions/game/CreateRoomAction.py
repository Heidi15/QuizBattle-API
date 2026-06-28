
import random
import string
import uuid
from app.DTOs.GameDTO import CreateRoomDTO, GameRoomResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.GameRoom import GameRoom
from app.Storage.GameRepository import GameRepository


def generate_room_code(length: int = 6) -> str:
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=length))


class CreateRoomAction:
    def __init__(self, repo: GameRepository):
        self.repo = repo

    def execute(self, dto: CreateRoomDTO, host_id: str) -> GameRoomResponse:
        room = GameRoom(
            id=str(uuid.uuid4()),
            code=generate_room_code(),
            host_id=host_id,
            category=dto.category,
            max_players=dto.max_players,
            num_questions=dto.num_questions,
        )
        saved = self.repo.save_room(room)
        bus.emit(GameEvents.ROOM_CREATED, saved.code)
        return GameRoomResponse.model_validate(saved)
