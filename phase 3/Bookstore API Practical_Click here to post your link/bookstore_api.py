"""
Bookstore's Inventory - Practical activity (Unit 5: Connecting Apps to Real-World Data via APIs)

Performs the four core REST operations (GET, POST, PUT, DELETE) against a
mockapi.io "books" resource. Each operation lives in its own function so it
can be reused or called independently (bonus exercise).
"""

import requests

# Paste your own mockapi.io "books" endpoint here, e.g.
# "https://<your-project-id>.mockapi.io/books"
API_URL = "https://6b0d8491895470b8a1606a96.mockapi.io/books"


def get_books():
    """GET all books and print the JSON response and status code."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        print("GET all books - status code:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as error:
        print("GET all books failed:", error)
        return None


def get_book(book_id):
    """GET a single book by id."""
    try:
        response = requests.get(f"{API_URL}/{book_id}", timeout=10)
        response.raise_for_status()
        print(f"GET book {book_id} - status code:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as error:
        print(f"GET book {book_id} failed:", error)
        return None


def add_book(book):
    """POST a new book using the json= parameter (expect 201 Created)."""
    try:
        response = requests.post(API_URL, json=book, timeout=10)
        response.raise_for_status()
        print("POST new book - status code:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as error:
        print("POST new book failed:", error)
        return None


def update_book(book_id, book):
    """PUT (replace) an existing book. The id is appended as a path segment."""
    try:
        response = requests.put(f"{API_URL}/{book_id}", json=book, timeout=10)
        response.raise_for_status()
        print(f"PUT book {book_id} - status code:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as error:
        print(f"PUT book {book_id} failed:", error)
        return None


def delete_book(book_id):
    """DELETE a book by id."""
    try:
        response = requests.delete(f"{API_URL}/{book_id}", timeout=10)
        response.raise_for_status()
        print(f"DELETE book {book_id} - status code:", response.status_code)
        print(response.json())
        return response.json()
    except requests.exceptions.HTTPError as error:
        print(f"DELETE book {book_id} failed:", error)
        return None


if __name__ == "__main__":
    # a. GET all books
    print("=== a. GET all books ===")
    get_books()

    # b. POST a 6th book
    print("\n=== b. POST a new book ===")
    new_book = {
        "title": "The Psychology of Money",
        "author": "Morgan Housel",
        "rating": "8",
    }
    add_book(new_book)

    # c. PUT - replace book with id 2
    print("\n=== c. PUT (replace) book 2 ===")
    updated_book = {
        "title": "Rich Dad Poor Dad",
        "author": "Robert Kiyosaki",
        "rating": "7",
    }
    update_book("2", updated_book)

    # d. DELETE book 3, then GET it again to confirm it is gone (expect 404)
    print("\n=== d. DELETE book 3 and confirm ===")
    delete_book("3")
    get_book("3")

    # Final state of the inventory
    print("\n=== Final list of books ===")
    get_books()
