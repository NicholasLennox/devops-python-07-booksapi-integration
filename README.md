# Books API with Integration Tests

This repository contains a small Flask application that exposes a simple **Books API** along with a suite of **integration tests** that verify its behaviour.

The API allows clients to retrieve, create, update, and delete books stored in memory. The tests interact with the application through its HTTP interface to confirm that the responses returned by the server match the expected behaviour.

The goal of this project is to demonstrate how developers verify API behaviour using automated integration tests.



## Project Structure

```
project/
│
├─ src/
│   └─ app.py
│
├─ tests/
│   ├─ conftest.py
│   └─ test_books_api.py
│
└─ pytest.ini
```

The `src` folder contains the Flask application.

The `tests` folder contains the integration test suite.

`pytest.ini` configures pytest so the test runner can locate the application code inside the `src` directory.



## Running the API

You can run the API server manually to experiment with the endpoints.

From the project root:

```
py src/app.py
```

The server will start on port **5000**.

You can then interact with the API using tools such as `curl`, Postman, or a browser.

Example request:

```
curl http://localhost:5000/books
```



## Running the Tests

The integration tests verify the behaviour of the API automatically.

Run the test suite from the project root:

```
py -m pytest
```

You should see pytest execute all tests and report whether they pass or fail.

The tests interact with the API using Flask’s **test client**, which sends HTTP requests directly to the application in a controlled test environment.



## API Endpoints

The API exposes the following endpoints.

### Retrieve All Books

```
GET /books
```

Returns a list of books stored by the server.

Example response:

```
[
  {"id": 1, "title": "Dune", "author": "Frank Herbert"},
  {"id": 2, "title": "The Hobbit", "author": "J.R.R. Tolkien"}
]
```



### Retrieve a Single Book

```
GET /books/{id}
```

Returns the book with the specified ID.

If the book does not exist, the server returns:

```
404 Not Found
```



### Create a Book

```
POST /books
```

Creates a new book.

Example request body:

```
{
  "title": "Neuromancer",
  "author": "William Gibson"
}
```

Successful requests return:

```
201 Created
```

If required fields are missing, the server returns:

```
400 Bad Request
```



### Update a Book

```
PUT /books/{id}
```

Updates an existing book.

If the book does not exist, the server returns:

```
404 Not Found
```

If required fields are missing, the server returns:

```
400 Bad Request
```



### Delete a Book

```
DELETE /books/{id}
```

Deletes the specified book.

Successful deletion returns:

```
204 No Content
```

If the book does not exist, the server returns:

```
404 Not Found
```

## Notes

The API stores data **in memory**, which means the book list resets whenever the application restarts.

This keeps the project simple and focused on demonstrating how integration tests verify API behaviour through HTTP interactions.
