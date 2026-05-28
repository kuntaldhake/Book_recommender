from api.google_books import fetch_books

books = fetch_books("fiction")

print(books)