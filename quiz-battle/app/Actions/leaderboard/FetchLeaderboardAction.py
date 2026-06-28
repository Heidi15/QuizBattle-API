# app/Actions/leaderboard/FetchLeaderboardAction.py
from app.DTOs.ScoreDTO import LeaderboardEntry
from app.Storage.LeaderboardRepository import LeaderboardRepository
from app.Storage.PlayerRepository import PlayerRepository


class FetchLeaderboardAction:
    def __init__(self, leaderboard_repo: LeaderboardRepository, player_repo: PlayerRepository):
        self.leaderboard_repo = leaderboard_repo
        self.player_repo = player_repo

    def execute(self, limit: int = 10) -> list[LeaderboardEntry]:
        top = self.leaderboard_repo.get_top(limit)
        entries = []

        for rank, (player_id, score) in enumerate(top, start=1):
            player = self.player_repo.find_by_id(player_id)
            if player:
                entries.append(LeaderboardEntry(
                    rank=rank,
                    username=player.username,
                    total_score=int(score),
                    games_played=player.games_played,
                    games_won=player.games_won,
                ))

        return entries
