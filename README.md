# 🎮 QuizBattle API

API multijoueur de quiz en temps réel — FastAPI + WebSockets + Redis.

## Flux de jeu

1. `POST /auth/register` → Créer un compte joueur
2. `POST /auth/login` → Récupérer un token JWT
3. `POST /game/rooms` → Créer une salle (hôte choisit catégorie + nb questions)
4. `POST /game/rooms/join?code=ABC123` → Rejoindre la salle
5. `WS /ws/game/{room_id}` → Connexion WebSocket temps réel
6. `POST /game/rooms/{id}/start` → Démarrer (hôte uniquement)
7. `POST /game/rooms/{id}/answer` → Soumettre une réponse (score avec bonus rapidité)
8. `POST /game/rooms/{id}/end` → Terminer + màj leaderboard Redis
9. `GET /leaderboard/` → Classement mondial

## Démarrage

```bash
cp .env.example .env
make dev
# → http://localhost:8000/docs
