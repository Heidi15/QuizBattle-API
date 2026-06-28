
def register_and_login(client, username="player1"):
    client.post("/auth/register", json={
        "username": username,
        "email": f"{username}@test.com",
        "password": "secret123",
    })
    resp = client.post("/auth/login", data={"username": username, "password": "secret123"})
    return resp.json()["access_token"]


def test_create_room(client):
    token = register_and_login(client)
    resp = client.post("/game/rooms", json={
        "category": "science",
        "max_players": 4,
        "num_questions": 5,
    }, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 201
    assert resp.json()["status"] == "waiting"
    assert len(resp.json()["code"]) == 6


def test_join_room(client):
    host_token = register_and_login(client, "host")
    player_token = register_and_login(client, "player2")

    room = client.post("/game/rooms", json={
        "category": "science", "max_players": 4, "num_questions": 5
    }, headers={"Authorization": f"Bearer {host_token}"}).json()

    resp = client.post(
        f"/game/rooms/join?code={room['code']}",
        headers={"Authorization": f"Bearer {player_token}"}
    )
    assert resp.status_code == 200


def test_list_waiting_rooms(client):
    token = register_and_login(client)
    client.post("/game/rooms", json={
        "category": "history", "max_players": 2, "num_questions": 3
    }, headers={"Authorization": f"Bearer {token}"})

    resp = client.get("/game/rooms", headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert len(resp.json()) >= 1
