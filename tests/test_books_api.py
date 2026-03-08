def test_get_books_returns_book_list(client):
    response = client.get("/books")

    assert response.status_code == 200

    data = response.get_json()

    assert isinstance(data, list)


def test_get_existing_book_returns_book(client):
    response = client.get("/books/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["id"] == 1
    assert data["title"] == "Dune"


def test_get_missing_book_returns_404(client):
    response = client.get("/books/999")

    assert response.status_code == 404


def test_create_book_returns_201(client):
    response = client.post(
        "/books",
        json={"title": "Neuromancer", "author": "William Gibson"}
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["title"] == "Neuromancer"
    assert data["author"] == "William Gibson"


def test_create_book_missing_title_returns_400(client):
    response = client.post(
        "/books",
        json={"author": "William Gibson"}
    )

    assert response.status_code == 400


def test_create_book_missing_author_returns_400(client):
    response = client.post(
        "/books",
        json={"title": "Neuromancer"}
    )

    assert response.status_code == 400


def test_update_existing_book_returns_updated_book(client):
    response = client.put(
        "/books/1",
        json={"title": "Dune Messiah", "author": "Frank Herbert"}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["title"] == "Dune Messiah"
    assert data["author"] == "Frank Herbert"


def test_update_missing_book_returns_404(client):
    response = client.put(
        "/books/999",
        json={"title": "Unknown", "author": "Nobody"}
    )

    assert response.status_code == 404


def test_update_book_missing_title_returns_400(client):
    response = client.put(
        "/books/1",
        json={"author": "Frank Herbert"}
    )

    assert response.status_code == 400


def test_delete_existing_book_returns_204(client):
    response = client.delete("/books/1")

    assert response.status_code == 204


def test_delete_missing_book_returns_404(client):
    response = client.delete("/books/999")

    assert response.status_code == 404