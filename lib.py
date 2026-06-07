import json
import os

# ------------------ Book Class ------------------
class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


# ------------------ Library Class ------------------
class Library:
    def __init__(self):
        self.books = {}
        self.load_data()

    # Add Book
    def add_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            print("Book ID already exists!")
            return

        title = input("Enter Title: ")
        author = input("Enter Author: ")

        self.books[book_id] = Book(book_id, title, author)
        self.save_data()

        print("Book added successfully!")

    # Search by Title
    def search_by_title(self):
        title = input("Enter title: ").lower()

        found = False

        for book in self.books.values():
            if title in book.title.lower():
                self.display_book(book)
                found = True

        if not found:
            print("No book found.")

    # Search by Author
    def search_by_author(self):
        author = input("Enter author: ").lower()

        found = False

        for book in self.books.values():
            if author in book.author.lower():
                self.display_book(book)
                found = True

        if not found:
            print("No book found.")

    # Issue Book
    def issue_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            if not self.books[book_id].issued:
                self.books[book_id].issued = True
                self.save_data()
                print("Book issued successfully.")
            else:
                print("Book already issued.")
        else:
            print("Book not found.")

    # Return Book
    def return_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            if self.books[book_id].issued:
                self.books[book_id].issued = False
                self.save_data()
                print("Book returned successfully.")
            else:
                print("Book was not issued.")
        else:
            print("Book not found.")

    # View All Books
    def view_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books.values():
            self.display_book(book)

    # Reports
    def generate_report(self):
        total_books = len(self.books)
        issued_books = sum(
            1 for book in self.books.values() if book.issued
        )

        available_books = total_books - issued_books

        print("\n----- REPORT -----")
        print("Total Books:", total_books)
        print("Issued Books:", issued_books)
        print("Available Books:", available_books)

    # Display Book
    def display_book(self, book):
        status = "Issued" if book.issued else "Available"

        print("\n--------------------")
        print("ID:", book.book_id)
        print("Title:", book.title)
        print("Author:", book.author)
        print("Status:", status)

    # Save Data
    def save_data(self):
        data = {}

        for book_id, book in self.books.items():
            data[book_id] = book.to_dict()

        with open("books.json", "w") as file:
            json.dump(data, file, indent=4)

    # Load Data
    def load_data(self):
        if os.path.exists("books.json"):
            with open("books.json", "r") as file:
                data = json.load(file)

                for book_id, details in data.items():
                    self.books[book_id] = Book(
                        details["book_id"],
                        details["title"],
                        details["author"],
                        details["issued"]
                    )

        # Edit Book
    def edit_book(self):
        book_id = input("Enter Book ID to edit: ")

        if book_id in self.books:
            print("Current Title:", self.books[book_id].title)
            print("Current Author:", self.books[book_id].author)

            new_title = input("Enter New Title: ")
            new_author = input("Enter New Author: ")

            self.books[book_id].title = new_title
            self.books[book_id].author = new_author

            self.save_data()
            print("Book updated successfully!")
        else:
            print("Book not found.")

    # Delete Book
    def delete_book(self):
        book_id = input("Enter Book ID to delete: ")

        if book_id in self.books:
            del self.books[book_id]

            self.save_data()
            print("Book deleted successfully!")
        else:
            print("Book not found.")


# ------------------ Main Program ------------------
library = Library()

while True:
    print("\n===== LIBRARY BOOK INVENTORY =====")
    print("1. Add Book")
    print("2. Search by Title")
    print("3. Search by Author")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. View All Books")
    print("7. Generate Report")
    print("8. Edit Book")
    print("9. Delete Book")
    print("10. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.search_by_title()

    elif choice == "3":
        library.search_by_author()

    elif choice == "4":
        library.issue_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        library.view_books()

    elif choice == "7":
        library.generate_report()

    elif choice == "8":
        library.edit_book()
    
    elif choice == "9":
        library.delete_book()
    
    elif choice == "10":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")
