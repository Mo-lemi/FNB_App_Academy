# Unit 5: Bookstore API practical

LMS activity: **"Bookstore API Practical: Click here to post your link"**.

`bookstore_api.py` manages a bookstore's inventory on a [mockapi.io](https://mockapi.io/) `books` resource,
using the `requests` library. Each REST operation has its own function:

| Function | Request |
|----------|---------|
| `get_books()` / `get_book(id)` | GET all books / one book |
| `add_book(book)` | POST a new book |
| `update_book(id, book)` | PUT (replace) a book |
| `delete_book(id)` | DELETE a book |

Running it lists the books, adds one, replaces book 2, deletes book 3 (then checks it's gone), and prints the final list.

Run: `pip install requests`, then `python bookstore_api.py`. It changes the live data on the mockapi.io project in `API_URL`.

The PNG files are screenshots of the Unit 5 lesson and activity pages.
