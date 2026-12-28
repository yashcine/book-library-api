from flask import Flask, request, jsonify
import sqlite3
import json
import os

app = Flask(__name__)
DATABASE = "books.db"
SEED_FILE = "seed_books.json"
def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn
def initialize_database():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)
    count = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    if count == 0 and os.path.exists(SEED_FILE):
        with open(SEED_FILE, "r", encoding="utf-8") as file:
            books = json.load(file)
        for book in books:
            conn.execute(
                "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                (book["title"], book["author"], book["year"])
            )
    conn.commit()
    conn.close()
def book_to_dict(book):
    return {
        "id": book["id"],
        "title": book["title"],
        "author": book["author"],
        "year": book["year"]
    }
def error(message):
    return jsonify({"error": message}), 400
initialize_database()
@app.route("/books", methods=["GET"])
def get_books():
    conn = get_connection()
    books = conn.execute("SELECT * FROM books").fetchall()
    conn.close()
    return jsonify([book_to_dict(book) for book in books])
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    conn = get_connection()
    book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (book_id,)
    ).fetchone()
    conn.close()
    if book is None:
        return jsonify({"error": "Book not found"}), 404

    return jsonify(book_to_dict(book))

@app.route("/books", methods=["POST"])
def create_book():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return error("Invalid JSON body")
    
    if not data.get("title"):
        return error("title is required")

    if not data.get("author"):
        return error("author is required")

    if isinstance(data.get("year"), bool) or not isinstance(data.get("year"), int):
        return error("year must be a number")

    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (data["title"], data["author"], data["year"])
    )
    conn.commit()

    book = conn.execute(
        "SELECT * FROM books WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()
    conn.close()

    return jsonify(book_to_dict(book)), 201

@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error("Invalid JSON body")
    if not data.get("title"):
        return error("title is required")
    if not data.get("author"):
        return error("author is required")
    if isinstance(data.get("year"), bool) or not isinstance(data.get("year"), int):
        return error("year must be a number")
    conn = get_connection()
    existing = conn.execute(
        "SELECT * FROM books WHERE id = ?", (book_id,)
    ).fetchone()
    if existing is None:
        conn.close()
        return jsonify({"error": "Book not found"}), 404
    conn.execute(
        "UPDATE books SET title = ?, author = ?, year = ? WHERE id = ?",
        (data["title"], data["author"], data["year"], book_id)
    )
    conn.commit()
    updated = conn.execute(
        "SELECT * FROM books WHERE id = ?", (book_id,)
    ).fetchone()
    conn.close()
    return jsonify(book_to_dict(updated)), 200
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    conn = get_connection()
    cursor = conn.execute(
        "DELETE FROM books WHERE id = ?", (book_id,)
    )
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        return jsonify({"error": "Book not found"}), 404
    return jsonify({"message": "Book deleted successfully"}), 200
if __name__ == "__main__":
    app.run(debug=True)
