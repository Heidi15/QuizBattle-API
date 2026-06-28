quiz-battle/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   └── redis.py
│   ├── Models/
│   │   ├── Player.py
│   │   ├── Question.py
│   │   ├── GameRoom.py
│   │   └── Score.py
│   ├── DTOs/
│   │   ├── PlayerDTO.py
│   │   ├── QuestionDTO.py
│   │   ├── GameDTO.py
│   │   └── ScoreDTO.py
│   ├── Actions/
│   │   ├── auth/
│   │   │   ├── RegisterAction.py
│   │   │   └── LoginAction.py
│   │   ├── game/
│   │   │   ├── CreateRoomAction.py
│   │   │   ├── JoinRoomAction.py
│   │   │   ├── StartGameAction.py
│   │   │   ├── SubmitAnswerAction.py
│   │   │   └── EndGameAction.py
│   │   └── leaderboard/
│   │       └── FetchLeaderboardAction.py
│   ├── Http/
│   │   └── Controllers/
│   │       ├── auth_controller.py
│   │       ├── game_controller.py
│   │       ├── question_controller.py
│   │       └── leaderboard_controller.py
│   ├── WebSockets/
│   │   └── game_ws.py
│   ├── Events/
│   │   └── GameEvents.py
│   ├── Listeners/
│   │   └── LogListener.py
│   ├── Providers/
│   │   └── EventServiceProvider.py
│   └── Storage/
│       ├── PlayerRepository.py
│       ├── QuestionRepository.py
│       ├── GameRepository.py
│       └── LeaderboardRepository.py
├── devops/
│   ├── docker/
│   │   ├── Dockerfile
│   │   ├── Dockerfile.prod
│   │   └── nginx/
│   │       └── nginx.conf
│   └── scripts/
│       └── entrypoint.sh
├── migrations/
│   └── env.py
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_game.py
│   └── test_leaderboard.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── docker-compose.yml
├── docker-compose.prod.yml
├── .env.example
├── alembic.ini
├── requirements.txt
├── requirements.dev.txt
├── Makefile
└── README.md
