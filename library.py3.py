# Task: Library Management System
# Add Book

books_details = []
while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    # --- OPTION 1: ADD BOOK ---
    if choice == "1":
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        category = input("Enter Category: ")

        book = {
            "Book ID": book_id,
            "Title": title,
            "Author": author,
            "Category": category
        }

        books_details.append(book)
        print("Book added successfully!")

    # --- OPTION 2: VIEW BOOKS ---
    elif choice == "2":
        if not books_details:
            print("The Library is currently empty.")
        else:
            print("\n--- Available Books ---")
            unique_categories = set()

            for book in books_details:
                print(f"ID: {book['Book ID']} | Title: {book['Title']} | Author: {book['Author']} | Category: {book['Category']}")
                unique_categories.add(book['Category'])

            print("\nUnique Categories available:", unique_categories)

    # --- OPTION 3: SEARCH BOOK ---
    elif choice == "3":
        search_title = input("Enter book title to search: ")
        found = False

        for book in books_details:
            if book["Title"].lower() == search_title.lower():
                print("\nBook Found:")
                print(book)
                found = True
                break

        if not found:
            print("Book not found.")

    # --- OPTION 4: EXIT ---
    elif choice == "4":
        print("Program Ended. Goodbye!")
        break

    else:
        print("Invalid Choice! Please enter a number between 1 and 4.")