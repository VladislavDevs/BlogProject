from fastapi.testclient import TestClient

def test_full_blog_flow(client: TestClient):
    # 1. Регистрация
    res = client.post("/api/v1/auth/register", json={"username": "testuser", "password": "password123"})
    assert res.status_code == 200

    # 2. Логин
    res = client.post("/api/v1/auth/login", data={"username": "testuser", "password": "password123"})
    assert res.status_code == 200
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 3. Создание поста
    res = client.post("/api/v1/posts/", json={"title": "Test Post", "content": "Initial content"}, headers=headers)
    assert res.status_code == 200
    post_id = res.json()["id"]

    # 4. Обновление поста (проверка истории)
    res = client.put(f"/api/v1/posts/{post_id}", json={"title": "Updated Title", "content": "Updated content"}, headers=headers)
    assert res.status_code == 200
    assert res.json()["title"] == "Updated Title"

    # 5. Комментарии
    res = client.post(f"/api/v1/posts/{post_id}/comments", json={"content": "Nice post!"}, headers=headers)
    assert res.status_code == 200
    comment_id = res.json()["id"]

    res = client.get(f"/api/v1/posts/{post_id}/comments")
    assert res.status_code == 200
    assert len(res.json()) == 1

    # 6. Удаление комментария
    res = client.delete(f"/api/v1/posts/comments/{comment_id}", headers=headers)
    assert res.status_code == 204

    # 7. Удаление поста
    res = client.delete(f"/api/v1/posts/{post_id}", headers=headers)
    assert res.status_code == 204

    # 8. Проверка, что пост удален
    res = client.get("/api/v1/posts/")
    assert len(res.json()) == 0