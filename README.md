# Book Library REST API
## Description
A simple REST API built using Python Flask and SQLite to manage a book library. It supports creating, reading, updating, and deleting book records.

## Technologies Used
- Python
- Flask
- SQLite
- pytest

## Features
- Add, view, update, and delete books.
- Stores book records permanently using SQLite.
- Loads 8 sample books from `seed_books.json` when the database is empty.
- Validates input and returns appropriate error messages.
- Includes 12 automated tests using pytest.

## API Endpoints

### 1. GET /books
Get all books.

Example:
```http
GET /books
```
Response: `200 OK` – Returns a list of books.

### 2. GET /books/1
Get a specific book.

Example:
```http
GET /books/1
```
Response:
```json
{
  "id": 1,
  "title": "Monsoon Letters",
  "author": "Asha Rao",
  "year": 2018
}
```

### 3. POST /books
Add a new book.

Example:
```json
{
  "title": "Learning to Fly Kites",
  "author": "Sana Qureshi",
  "year": 2024
}
```
Response: `201 Created` – Returns the new book.

### 4. PUT /books/9
Update an existing book.

Example:
```json
{
  "title": "Learning to Fly Kites",
  "author": "Sana Qureshi",
  "year": 2025
}
```
Response: `200 OK` – Returns the updated book.

### 5. DELETE /books/9
Delete a book.

Example:
```http
DELETE /books/9
```
Response: `200 OK` – Book deleted successfully.

## Error Handling
- `400 Bad Request` – Missing title, missing author, invalid year, or invalid JSON.
- `404 Not Found` – Book does not exist or the ID is invalid.

## Project Files
- `app.py` – Main Flask application.
- `test_api.py` – Automated tests.
- `seed_books.json` – Eight sample books.
- `requirements.txt` – Required Python packages.
- `books.db` – SQLite database, created automatically.

## How to Run

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

Start the server:
```bash
python app.py
```

The API runs at:
`http://127.0.0.1:5000`

## Run Tests
```bash
python -m pytest -v
```

All 12 tests should pass.

## Test Results
12 automated tests passed successfully.
