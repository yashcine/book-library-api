import pytest
import app as book_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test_books.db"
    monkeypatch.setattr(book_app, "DATABASE", str(test_db))
    book_app.initialize_database()
    book_app.app.config["TESTING"] = True
    with book_app.app.test_client() as client:
        yield client
def test_get_all_books(client):
    response = client.get("/books")
    assert response.status_code == 200
    books = response.get_json()
    assert len(books) == 8
    for book in books:
        assert all(key in book for key in ["id", "title", "author", "year"])
def test_get_first_book(client):
    response = client.get("/books/1")
    assert response.status_code == 200
    assert response.get_json()["title"] == "Monsoon Letters"
def test_create_book(client):
    response = client.post("/books", json={
        "title": "Learning to Fly Kites",
        "author": "Sana Qureshi",
        "year": 2024
    })
    assert response.status_code == 201
    assert response.get_json()["id"] == 9

def test_missing_title(client):
    response = client.post("/books", json={
        "author": "No Title",
        "year": 2020
    })
    assert response.status_code == 400
    assert response.get_json()["error"] == "title is required"
def test_missing_author(client):
    response = client.post("/books", json={
        "title": "No Author",
        "year": 2020
    })
    assert response.status_code == 400
    assert response.get_json()["error"] == "author is required"
def test_invalid_year(client):
    response = client.post("/books", json={
        "title": "Bad Year",
        "author": "X",
        "year": "twenty"
    })
    assert response.status_code == 400
    assert response.get_json()["error"] == "year must be a number"
def test_invalid_json(client):
    response = client.post(
        "/books",
        data="not json",
        content_type="text/plain"
    )
    assert response.status_code == 400
def test_update_book(client):
    client.post("/books", json={
        "title": "Learning to Fly Kites",
        "author": "Sana Qureshi",
        "year": 2024
    })
    response = client.put("/books/9", json={
        "title": "Learning to Fly Kites",
        "author": "Sana Qureshi",
        "year": 2025
    })

    assert response.status_code == 200
    assert response.get_json()["year"] == 2025

def test_update_nonexistent_book(client):
    response = client.put("/books/999", json={
        "title": "Unknown",
        "author": "Nobody",
        "year": 2020
    })
    assert response.status_code == 404
def test_delete_book(client):
    client.post("/books", json={
        "title": "Learning to Fly Kites",
        "author": "Sana Qureshi",
        "year": 2024
    })
    response = client.delete("/books/9")
    assert response.status_code == 200
def test_get_deleted_book(client):
    client.post("/books", json={
        "title": "Learning to Fly Kites",
        "author": "Sana Qureshi",
        "year": 2024
    })
    client.delete("/books/9")
    response = client.get("/books/9")
    assert response.status_code == 404
def test_invalid_book_id(client):
    response = client.get("/books/abc")

    assert response.status_code in [400, 404]
