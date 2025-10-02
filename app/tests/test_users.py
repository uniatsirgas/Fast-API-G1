from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_crud_flow():
    # create
    r = client.post("/users", json={
        "username": "pablo",
        "email": "pablo@example.com",
        "full_name": "Pablo Test"
    })
    assert r.status_code == 201
    user = r.json()
    uid = user["id"]

    # list
    r = client.get("/users")
    assert r.status_code == 200
    assert any(u["id"] == uid for u in r.json())

    # get
    r = client.get(f"/users/{uid}")
    assert r.status_code == 200
    assert r.json()["username"] == "pablo"

    # update
    r = client.put(f"/users/{uid}", json={"full_name": "Pablo Updated"})
    assert r.status_code == 200
    assert r.json()["full_name"] == "Pablo Updated"

    # delete
    r = client.delete(f"/users/{uid}")
    assert r.status_code == 204

    # get not found
    r = client.get(f"/users/{uid}")
    assert r.status_code == 404

def test_username_unique():
    r1 = client.post("/users", json={
        "username": "unique",
        "email": "u1@example.com"
    })
    assert r1.status_code == 201
    r2 = client.post("/users", json={
        "username": "Unique",  # case-insensitive
        "email": "u2@example.com"
    })
    assert r2.status_code == 409
