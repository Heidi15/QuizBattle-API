
from sqlalchemy.orm import Session
from app.Models.GameRoom import GameRoom, RoomStatus
from app.Models.Score import Score


class GameRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_by_code(self, code: str) -> GameRoom | None:
        return self.db.query(GameRoom).filter(GameRoom.code == code).first()

    def find_by_id(self, room_id: str) -> GameRoom | None:
        return self.db.query(GameRoom).filter(GameRoom.id == room_id).first()

    def find_waiting_rooms(self) -> list[GameRoom]:
        return (
            self.db.query(GameRoom)
            .filter(GameRoom.status == RoomStatus.WAITING)
            .all()
        )

    def find_scores_for_room(self, room_id: str) -> list[Score]:
        return (
            self.db.query(Score)
            .filter(Score.room_id == room_id)
            .order_by(Score.points.desc())
            .all()
        )

    def find_player_score_in_room(self, room_id: str, player_id: str) -> Score | None:
        return (
            self.db.query(Score)
            .filter(Score.room_id == room_id, Score.player_id == player_id)
            .first()
        )

    def save_room(self, room: GameRoom) -> GameRoom:
        self.db.add(room)
        self.db.commit()
        self.db.refresh(room)
        return room

    def save_score(self, score: Score) -> Score:
        self.db.add(score)
        self.db.commit()
        self.db.refresh(score)
        return score
