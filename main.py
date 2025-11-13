from datetime import datetime, timedelta


library_books = [
    {
        "id": "B1",
        "title": "The Lightning Thief",
        "author": "Rick Riordan",
        "genre": "Fantasy",
        "available": True,
        "due_date": None,
        "checkouts": 2
    },
    {
        "id": "B2",
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "genre": "Historical",
        "available": False,
        "due_date": "2025-11-01",
        "checkouts": 5
    },
    {
        "id": "B3",
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "genre": "Classic",
        "available": True,
        "due_date": None,
        "checkouts": 3
    },
    {
        "id": "B4",
        "title": "1984",
        "author": "George Orwell",
        "genre": "Dystopian",
        "available": True,
        "due_date": None,
        "checkouts": 4
    },
    {
        "id": "B5",
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "genre": "Romance",
        "available": True,
        "due_date": None,
        "checkouts": 6
    },
    {
        "id": "B6",
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "genre": "Fantasy",
        "available": False,
        "due_date": "2025-11-10",
        "checkouts": 8
    },
    {
        "id": "B7",
        "title": "Fahrenheit 451",
        "author": "Ray Bradbury",
        "genre": "Science Fiction",
        "available": True,
        "due_date": None,
        "checkouts": 1
    },
    {
        "id": "B8",
        "title": "The Catcher in the Rye",
        "author": "J.D. Salinger",
        "genre": "Coming-of-Age",
        "available": False,
        "due_date": "2025-11-12",
        "checkouts": 3
    }
]

# Level 1: View available books
def print_available_books():
    print("\nAvailable Books:")
    found = False
    for book in library_books:
        if book['available']:
            print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}")
            found = True
    if not found:
        print("No books available")

# Level 2: Search books
def print_search_results():
    search_term = input("Enter author or genre to search: ").lower()
    print(f"\nSearch Results for '{search_term}':")
    found = False
    for book in library_books:
        if (search_term in book['author'].lower() or 
            search_term in book['genre'].lower()):
            print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}, Genre: {book['genre']}")
            found = True
    if not found:
        print("No books found")

# Level 3: Checkout book
def checkout_book():
    try:
        book_id = int(input("Enter book ID to checkout: "))
        for book in library_books:
            if book['id'] == book_id:
                if book['available']:
                    book['available'] = False
                    book['due_date'] = datetime.now() + timedelta(weeks=2)
                    book['checkouts'] += 1
                    print(f"Successfully checked out: '{book['title']}'")
                    print(f"Due date: {book['due_date'].strftime('%Y-%m-%d')}")
                else:
                    print(f"'{book['title']}' is already checked out")
                return
        print("Book ID not found")
    except ValueError:
        print("Please enter a valid number")

# Level 4: Return book
def return_book():
    try:
        book_id = int(input("Enter book ID to return: "))
        for book in library_books:
            if book['id'] == book_id:
                if not book['available']:
                    book['available'] = True
                    book['due_date'] = None
                    print(f"Successfully returned: '{book['title']}'")
                else:
                    print(f"'{book['title']}' is already available")
                return
        print("Book ID not found")
    except ValueError:
        print("Please enter a valid number")

# Level 4: View overdue books
def print_overdue_books():
    print("\nOverdue Books:")
    found = False
    today = datetime.now()
    for book in library_books:
        if not book['available'] and book['due_date'] and book['due_date'] < today:
            print(f"ID: {book['id']}, Title: {book['title']}, Due: {book['due_date'].strftime('%Y-%m-%d')}")
            found = True
    if not found:
        print("No overdue books")

# Level 5: Menu system
def show_menu():
    while True:
        print("\n" + "="*40)
        print("LIBRARY MANAGEMENT SYSTEM")
        print("="*40)
        print("1. View available books")
        print("2. Search books")
        print("3. Checkout a book")
        print("4. Return a book")
        print("5. View overdue books")
        print("6. Exit")
        print("="*40)
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            print_available_books()
        elif choice == '2':
            print_search_results()
        elif choice == '3':
            checkout_book()
        elif choice == '4':
            return_book()
        elif choice == '5':
            print_overdue_books()
        elif choice == '6':
            print("Thank you for using the Library System!")
            break
        else:
            print("Invalid choice. Please enter 1-6.")

# Run the program
if __name__ == "__main__":
    show_menu()