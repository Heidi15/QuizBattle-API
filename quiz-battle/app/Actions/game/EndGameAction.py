# app/Actions/game/EndGameAction.py
from app.DTOs.ScoreDTO import ScoreResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.GameRoom import RoomStatus
from app.Storage.GameRepository import GameRepository
from app.Storage.LeaderboardRepository import LeaderboardRepository
from app.Storage.PlayerRepository import PlayerRepository


class EndGameAction:
    def __init__(
        self,
        game_repo: GameRepository,
        player_repo: PlayerRepository,
        leaderboard_repo: LeaderboardRepository,
    ):
        self.game_repo = game_repo
        self.player_repo = player_repo
        self.leaderboard_repo = leaderboard_repo

    def execute(self, room_id: str, host_id: str) -> list[ScoreResponse]:
        room = self.game_repo.find_by_id(room_id)
        if not room or room.host_id != host_id:
            raise ValueError("Action non autorisée")

        room.status = RoomStatus.FINISHED
        self.game_repo.save_room(room)

        scores = self.game_repo.find_scores_for_room(room_id)
        results = []

        for i, score in enumerate(scores):
            player = self.player_repo.find_by_id(score.player_id)
            if player:
                player.total_score += score.points
                player.games_played += 1
                if i == 0:  # premier = vainqueur
                    player.games_won += 1
                self.player_repo.save(player)
                self.leaderboard_repo.update_score(player.id, score.points)

                results.append(ScoreResponse(
                    player_id=player.id,
                    username=player.username,
                    points=score.points,
                    correct_answers=score.correct_answers,
                    wrong_answers=score.wrong_answers,
                ))

        bus.emit(GameEvents.GAME_ENDED, room_id)
        return results
