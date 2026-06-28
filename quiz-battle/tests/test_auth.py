# tests/test_auth.py
def test_register(client):
    resp = client.post("/auth/register", json={
        "username": "player1",
        "email": "player1@test.com",
        "password": "secret123",
    })
    assert resp.status_code == 201
    assert resp.json()["username"] == "player1"


def test_register_duplicate(client):
    data = {"username": "player1", "email": "p@test.com", "password": "secret123"}
    client.post("/auth/register", json=data)
    resp = client.post("/auth/register", json=data)
    assert resp.status_code == 400


def test_login(client):
    client.post("/auth/register", json={
        "username": "player1", "email": "p@test.com", "password": "secret123"
    })
    resp = client.post("/auth/login", data={
        "username": "player1", "password": "secret123"
    })
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_login_wrong_password(client):
    client.post("/auth/register", json={
        "username": "player1", "email": "p@test.com", "password": "secret123"
    })
    resp = client.post("/auth/login", data={
        "username": "player1", "password": "WRONG"
    })
    assert resp.status_code == 401
