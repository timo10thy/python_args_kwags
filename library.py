library = []
def add_book(book_id, title, author, available=True, **kwargs):
	book = {
		"id": book_id,
		"title": title,
		"author": author,
		"available": available
	}
	book.update(kwargs)
	library.append(book)
	return f"Book {title} added successfully!"
def search_books(*args):
	results = []
	for book in library:
		searchable_text = f"{book['title']} {book['author']}".lower()
		if any(term.lower() in searchable_text for term in args):
			results.append(book)
	return results
def borrow_book(book_id):
	for book in library:
		if book["id"] == book_id:
			if book["available"]:
				book["available"] = False
				return f"You borrowed {book['title']}"
			else:
				return f"Book {book['title']} not available"
	return "Book not found"

print(add_book(1, "Things Fall Apart", "Chinua Achebe", year=1958, genre="Novel"))

print(add_book(2, "How Europe Underdeveloped Africa", "Walter Rodney", year=1972, genre="History"))

print(search_books("Achebe", "Europe"))

print(borrow_book(1))

print(borrow_book(1))

print(borrow_book(2))

