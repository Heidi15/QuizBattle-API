# app/Actions/game/StartGameAction.py
import json
from app.Events.GameEvents import GameEvents, bus
from app.Models.GameRoom import RoomStatus
from app.Storage.GameRepository import GameRepository
from app.Storage.QuestionRepository import QuestionRepository
from app.core.redis import get_redis


class StartGameAction:
    def __init__(self, game_repo: GameRepository, question_repo: QuestionRepository):
        self.game_repo = game_repo
        self.question_repo = question_repo
        self.redis = get_redis()

    def execute(self, room_id: str, host_id: str) -> dict:
        room = self.game_repo.find_by_id(room_id)
        if not room:
            raise ValueError("Salle introuvable")
        if room.host_id != host_id:
            raise ValueError("Seul l'hôte peut démarrer la partie")
        if room.status != RoomStatus.WAITING:
            raise ValueError("La partie a déjà commencé")

        questions = self.question_repo.find_by_category(
            room.category, room.num_questions
        )
        if not questions:
            raise ValueError("Aucune question disponible pour cette catégorie")

        # Stocker les questions dans Redis pour la session de jeu
        questions_data = [
            {
                "id": q.id,
                "text": q.text,
                "choice_a": q.choice_a,
                "choice_b": q.choice_b,
                "choice_c": q.choice_c,
                "choice_d": q.choice_d,
                "correct_answer": q.correct_answer,
            }
            for q in questions
        ]
        self.redis.setex(
            f"game:{room_id}:questions",
            3600,  # expire dans 1h
            json.dumps(questions_data),
        )

        room.status = RoomStatus.IN_PROGRESS
        room.current_question_index = 0
        self.game_repo.save_room(room)

        bus.emit(GameEvents.GAME_STARTED, room.code)
        return {"room_id": room_id, "total_questions": len(questions)}
