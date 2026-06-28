# app/Actions/game/SubmitAnswerAction.py
import json
from app.DTOs.GameDTO import SubmitAnswerDTO
from app.Events.GameEvents import GameEvents, bus
from app.Storage.GameRepository import GameRepository
from app.core.config import settings
from app.core.redis import get_redis


class SubmitAnswerAction:
    def __init__(self, repo: GameRepository):
        self.repo = repo
        self.redis = get_redis()

    def execute(self, dto: SubmitAnswerDTO, player_id: str) -> dict:
        room = self.repo.find_by_id(dto.room_id)
        if not room:
            raise ValueError("Salle introuvable")

        # Récupérer les questions depuis Redis
        raw = self.redis.get(f"game:{dto.room_id}:questions")
        if not raw:
            raise ValueError("Session de jeu expirée")

        questions = json.loads(raw)
        question = next((q for q in questions if q["id"] == dto.question_id), None)
        if not question:
            raise ValueError("Question introuvable")

        is_correct = dto.answer == question["correct_answer"]

        # Calcul du score avec bonus rapidité
        points = 0
        if is_correct:
            time_ratio = max(0, 1 - dto.elapsed_seconds / settings.QUESTION_TIME_SECONDS)
            points = int(settings.MAX_POINTS_PER_QUESTION * (0.5 + 0.5 * time_ratio))

        # Mettre à jour le score du joueur dans la salle
        score = self.repo.find_player_score_in_room(dto.room_id, player_id)
        if score:
            score.points += points
            if is_correct:
                score.correct_answers += 1
            else:
                score.wrong_answers += 1
            self.repo.save_score(score)

        bus.emit(GameEvents.ANSWER_SUBMITTED, {
            "player": player_id,
            "correct": is_correct,
            "points": points,
        })

        return {
            "correct": is_correct,
            "points_earned": points,
            "correct_answer": question["correct_answer"],
        }
