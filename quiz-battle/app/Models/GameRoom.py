# app/Models/GameRoom.py
from datetime import datetime, timezone
from enum import Enum as PyEnum
from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class RoomStatus(str, PyEnum):
    WAITING = "waiting"       # En attente de joueurs
    IN_PROGRESS = "in_progress"  # Partie en cours
    FINISHED = "finished"    # Partie terminée


class GameRoom(Base):
    __tablename__ = "game_rooms"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    code: Mapped[str] = mapped_column(String, unique=True, nullable=False)  
    host_id: Mapped[str] = mapped_column(String, ForeignKey("players.id"))
    category: Mapped[str] = mapped_column(String, nullable=False)
    max_players: Mapped[int] = mapped_column(Integer, default=4)
    num_questions: Mapped[int] = mapped_column(Integer, default=10)
    status: Mapped[RoomStatus] = mapped_column(Enum(RoomStatus), default=RoomStatus.WAITING)
    current_question_index: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )

    host: Mapped["Player"] = relationship("Player", foreign_keys=[host_id])
    scores: Mapped[list["Score"]] = relationship("Score", back_populates="room")
