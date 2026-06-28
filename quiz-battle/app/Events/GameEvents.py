from collections import defaultdict
from typing import Any, Callable


class EventBus:
    _subscribers: dict[str, list[Callable]] = defaultdict(list)

    @classmethod
    def on(cls, event: str, handler: Callable) -> None:
        cls._subscribers[event].append(handler)

    @classmethod
    def emit(cls, event: str, payload: Any = None) -> None:
        for handler in cls._subscribers.get(event, []):
            handler(payload)


bus = EventBus()


class GameEvents:
    PLAYER_REGISTERED    = "PLAYER_REGISTERED"
    PLAYER_LOGGED_IN     = "PLAYER_LOGGED_IN"
    ROOM_CREATED         = "ROOM_CREATED"
    PLAYER_JOINED        = "PLAYER_JOINED"
    GAME_STARTED         = "GAME_STARTED"
    ANSWER_SUBMITTED     = "ANSWER_SUBMITTED"
    QUESTION_ENDED       = "QUESTION_ENDED"
    GAME_ENDED           = "GAME_ENDED"
