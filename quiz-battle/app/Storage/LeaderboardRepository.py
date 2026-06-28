# app/Storage/LeaderboardRepository.py
"""Classement global stocké dans Redis pour un accès instantané."""
import redis


class LeaderboardRepository:
    LEADERBOARD_KEY = "leaderboard:global"

    def __init__(self, r: redis.Redis):
        self.redis = r

    def update_score(self, player_id: str, points: int) -> None:
        self.redis.zincrby(self.LEADERBOARD_KEY, points, player_id)

    def get_top(self, limit: int = 10) -> list[tuple[str, float]]:
        """Retourne [(player_id, score), ...] triés par score DESC."""
        return self.redis.zrevrange(
            self.LEADERBOARD_KEY, 0, limit - 1, withscores=True
        )

    def get_rank(self, player_id: str) -> int | None:
        rank = self.redis.zrevrank(self.LEADERBOARD_KEY, player_id)
        return rank + 1 if rank is not None else None
