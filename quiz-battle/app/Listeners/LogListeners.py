import logging
from app.Events.GameEvents import GameEvents, bus

logger = logging.getLogger("quizbattle")


class LogListener:
    @staticmethod
    def register() -> None:
        bus.on(GameEvents.PLAYER_REGISTERED, lambda p: logger.info(f"[Event] Joueur inscrit : {p}"))
        bus.on(GameEvents.PLAYER_LOGGED_IN,  lambda p: logger.info(f"[Event] Connexion : {p}"))
        bus.on(GameEvents.ROOM_CREATED,      lambda r: logger.info(f"[Event] Salle créée : {r}"))
        bus.on(GameEvents.PLAYER_JOINED,     lambda p: logger.info(f"[Event] Joueur rejoint : {p}"))
        bus.on(GameEvents.GAME_STARTED,      lambda r: logger.info(f"[Event] Partie démarrée : {r}"))
        bus.on(GameEvents.ANSWER_SUBMITTED,  lambda a: logger.info(f"[Event] Réponse soumise : {a}"))
        bus.on(GameEvents.GAME_ENDED,        lambda r: logger.info(f"[Event] Partie terminée : {r}"))
