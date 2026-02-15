def test_create_chat_success(client):
    r = client.post("/chats/", json={"title": "My chat"})
    assert r.status_code == 201

    data = r.json()
    assert data["id"] == 1
    assert data["title"] == "My chat"
    assert "created_at" in data


def test_create_chat_trims_title(client):
    r = client.post("/chats/", json={"title": "   My chat   "})
    assert r.status_code == 201
    assert r.json()["title"] == "My chat"


def test_send_message_to_missing_chat_returns_404(client):
    r = client.post("/chats/999/messages/", json={"text": "hi"})
    assert r.status_code == 404
    assert r.json()["detail"] == "Chat not found"


def test_send_messages_and_get_chat_with_limit(client):
    r = client.post("/chats/", json={"title": "Chat"})
    assert r.status_code == 201
    chat_id = r.json()["id"]

    client.post(f"/chats/{chat_id}/messages/", json={"text": "m1"})
    assert r.status_code == 201

    client.post(f"/chats/{chat_id}/messages/", json={"text": "m2"})
    assert r.status_code == 201

    client.post(f"/chats/{chat_id}/messages/", json={"text": "m3"})
    assert r.status_code == 201

    r = client.get(f"/chats/{chat_id}", params={"limit": 2})
    assert r.status_code == 200
    data = r.json()

    assert data["chat"]["id"] == chat_id

    texts = [m["text"] for m in data["messages"]]
    assert texts == ["m2", "m3"]


def test_delete_chat_cascades_messages(client, engine):
    r = client.post("/chats/", json={"title": "Chat"})
    assert r.status_code == 201
    chat_id = r.json()["id"]

    r = client.post(f"/chats/{chat_id}/messages/", json={"text": "hello"})
    assert r.status_code == 201

    r = client.delete(f"/chats/{chat_id}")
    assert r.status_code == 204

    r = client.get(f"/chats/{chat_id}")
    assert r.status_code == 404

    with engine.begin() as conn:
        count = conn.exec_driver_sql(
            "SELECT COUNT(*) FROM messages;").scalar_one()
    assert count == 0
