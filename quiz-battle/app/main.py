
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, WebSocket

from app.core.config import settings
from app.Http.Controllers import (
    auth_controller,
    game_controller,
    leaderboard_controller,
    question_controller,
)
from app.Providers.EventServiceProvider import EventServiceProvider
from app.WebSockets.game_ws import game_ws_endpoint

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(name)s - %(message)s"
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    EventServiceProvider.boot()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API multijoueur de quiz en temps réel",
    lifespan=lifespan,
)

# Routes HTTP
app.include_router(auth_controller.router)
app.include_router(game_controller.router)
app.include_router(question_controller.router)
app.include_router(leaderboard_controller.router)


# WebSocket temps réel
@app.websocket("/ws/game/{room_id}")
async def websocket_game(room_id: str, ws: WebSocket):
    await game_ws_endpoint(room_id, ws)


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok", "version": settings.APP_VERSION}
