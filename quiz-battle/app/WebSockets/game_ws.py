
"""
WebSocket pour recevoir les événements de jeu en temps réel :
- question suivante
- scores en direct
- fin de partie
"""
import json
from fastapi import WebSocket, WebSocketDisconnect


class ConnectionManager:
    """Gère les connexions WebSocket par salle de jeu."""

    def __init__(self):
        # { room_id: [WebSocket, ...] }
        self.rooms: dict[str, list[WebSocket]] = {}

    async def connect(self, room_id: str, ws: WebSocket) -> None:
        await ws.accept()
        self.rooms.setdefault(room_id, []).append(ws)

    def disconnect(self, room_id: str, ws: WebSocket) -> None:
        if room_id in self.rooms:
            self.rooms[room_id].discard(ws)

    async def broadcast(self, room_id: str, message: dict) -> None:
        for ws in list(self.rooms.get(room_id, [])):
            try:
                await ws.send_text(json.dumps(message))
            except Exception:
                pass


manager = ConnectionManager()


async def game_ws_endpoint(room_id: str, ws: WebSocket):
    await manager.connect(room_id, ws)
    try:
        while True:
            data = await ws.receive_text()
            # Relay du message à tous les joueurs de la salle
            await manager.broadcast(room_id, {"from": "player", "data": data})
    except WebSocketDisconnect:
        manager.disconnect(room_id, ws)
        await manager.broadcast(room_id, {"event": "player_left"})
