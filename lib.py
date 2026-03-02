import json

print("Welcome to the Library Management System")

try:
    with open("books.json", "r") as file:
        books = json.load(file)
except FileNotFoundError:
    books = {}

def save_books():
    with open("books.json", "w") as file:
        json.dump(books, file)
    print("Data saved successfully.")


def view_books():
    if not books:
        print("No books available.")
        return

    for name, details in books.items():
        print("\nBook:", name)
        print("Author:", details["author"])
        print("Price:", details["price"])
        print("Copies:", details["copies"])


def add_books():
    name = input("Enter book name: ")
    author = input("Enter author name: ")
    price = int(input("Enter price: "))
    copies = int(input("Enter number of copies: "))

    books[name] = {
        "author": author,
        "price": price,
        "copies": copies
    }

    save_books()


def search_book():
    name = input("Enter book name to search: ")
    if name in books:
        details = books[name]
        print("\nBook Found!")
        print("Author:", details["author"])
        print("Price:", details["price"])
        print("Copies:", details["copies"])
    else:
        print("Book not found.")


def update_book():
    name = input("Enter book name to update: ")

    if name in books:
        print("Leave blank if you don't want to change value.")

        author = input("New author: ")
        price = input("New price: ")
        copies = input("New copies: ")

        if author:
            books[name]["author"] = author
        if price:
            books[name]["price"] = int(price)
        if copies:
            books[name]["copies"] = int(copies)

        save_books()
        print("Book updated successfully.")
    else:
        print("Book not found.")


def delete_book():
    name = input("Enter book name to delete: ")
    if name in books:
        del books[name]
        save_books()
        print("Book deleted.")
    else:
        print("Book not found.")


while True:
    print("\n1. View Books")
    print("2. Add Book")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter valid number.")
        continue

    if choice == 1:
        view_books()
    elif choice == 2:
        add_books()
    elif choice == 3:
        search_book()
    elif choice == 4:
        update_book()
    elif choice == 5:
        delete_book()
    elif choice == 6:
        break
    else:
        print("Invalid choice.")