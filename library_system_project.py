"""
Library Book Management System (SKELETON)
ICT 116 - Programming Essentials in Python

A console application that lets a librarian add books, borrow and return
books, calculate late fees, and view the catalog, statistics, genres and
borrowing history.

Data structures used:
    dict  -> catalog of book records keyed by book_id
    list  -> borrowing history log and recently added books
    tuple -> fee rules (grace_days, daily_rate) and fixed metadata
    set   -> unique genres

Status: every function below has its final name, parameters, return type and
docstring. Replace each "TODO" with real code. Do NOT rename functions or
change parameters without agreeing with the whole group.
"""

# ======================================================================
# 1. CONSTANTS (tuple)
# ======================================================================
# (grace_days, daily_rate) - grace days are free, then the rate applies
FEE_RULES = (0, 2.0)

MENU_TEXT = """
===== LIBRARY BOOK MANAGEMENT SYSTEM =====
1. Add a book
2. Borrow a book
3. Return a book
4. Calculate late fee
5. View all books and statistics
6. Search books by genre
7. View borrowing history
8. View genres
9. Exit
"""


# ======================================================================
# 2. INPUT HELPERS (validated input, used by the menu handlers)
# ======================================================================
def read_text(prompt):
    """Ask for text and keep asking until the answer is not empty.

    Args:
        prompt (str): message shown to the user.

    Returns:
        str: the cleaned (stripped) non-empty text.
    """
    # TODO: while loop, strip(), reject empty strings
    raise NotImplementedError


def read_int(prompt):
    """Ask for a whole number and keep asking until it is valid.

    Args:
        prompt (str): message shown to the user.

    Returns:
        int: the number entered (use try / except ValueError).
    """
    # TODO: while loop + try/except ValueError
    raise NotImplementedError


def read_float(prompt):
    """Ask for a decimal number that is zero or positive.

    Args:
        prompt (str): message shown to the user.

    Returns:
        float: the non-negative number entered.
    """
    # TODO: while loop + try/except ValueError, reject negative values
    raise NotImplementedError


# ======================================================================
# 3. CORE OPERATIONS (Task 2 / Task 3 functions)
# ======================================================================
def add_book(catalog, genres, recent, book_id, title, author, genre, price):
    """Add a new book after checking that the ID is unique.

    Args:
        catalog (dict): book records keyed by book_id.
        genres (set): unique genres, updated with the new genre.
        recent (list): recently added book IDs, updated with book_id.
        book_id (str): unique book identifier.
        title (str): book title.
        author (str): author name.
        genre (str): book genre.
        price (float): book price (must be >= 0).

    Returns:
        tuple: (success: bool, message: str)
    """
    # TODO: Algorithm A
    #   1. reject duplicate book_id
    #   2. reject empty text or negative price
    #   3. store {"title", "author", "genre", "price",
    #             "available": True, "borrower": None}
    #   4. genres.add(genre); recent.append(book_id)
    return False, "add_book is not implemented yet"


def borrow_book(catalog, history, book_id, borrower):
    """Lend a book if it exists and is currently available.

    Args:
        catalog (dict): book records keyed by book_id.
        history (list): borrowing log, updated with a BORROWED entry.
        book_id (str): ID of the book to borrow.
        borrower (str): name of the borrower.

    Returns:
        tuple: (success: bool, message: str)
    """
    # TODO: Algorithm B (borrow)
    #   not found -> error | already borrowed -> error
    #   else available = False, borrower = name,
    #   history.append((book_id, borrower, "BORROWED"))
    return False, "borrow_book is not implemented yet"


def return_book(catalog, history, book_id):
    """Receive a book back if it exists and is currently borrowed.

    Args:
        catalog (dict): book records keyed by book_id.
        history (list): borrowing log, updated with a RETURNED entry.
        book_id (str): ID of the book being returned.

    Returns:
        tuple: (success: bool, message: str)
    """
    # TODO: Algorithm B (return)
    #   not found -> error | already available -> error
    #   else available = True, borrower = None,
    #   history.append((book_id, borrower, "RETURNED"))
    return False, "return_book is not implemented yet"

def return_book(catalog, history, book_id):
    if book_id not in catalog:
        return False, "Error: Book not found"

    if catalog[book_id]["available"]:
        return False, "Error: This book is already available "

    borrower = catalog[book_id]["borrower"]

    catalog[book_id]["available"] = True
    catalog[book_id]["borrower"] = None

    history.append((book_id, borrower, "RETURNED"))

    return True, f"Book '{catalog[book_id]['title']}' returned successfully "


def calculate_fine(overdue_days, daily_rate=FEE_RULES[1],grace_days=FEE_RULES[0]):
    overdue_days = max(0, overdue_days)
    if daily_rate < 0:
        raise ValueError("Daily rate cannot be negative")

    if grace_days < 0:
        raise ValueError("Grace days cannot be negative")

    fine = max(0, overdue_days - grace_days) * daily_rate

    return fine

    # TODO: Algorithm C
    raise NotImplementedError


# ======================================================================
# 4. DISPLAY AND SEARCH FUNCTIONS
# ======================================================================
def display_catalog_and_stats(catalog, genres):
    """Print all books in aligned columns plus statistics.

    Statistics: total books, available count, borrowed count,
    total value of all books, and the number of genres.

    Args:
        catalog (dict): book records keyed by book_id.
        genres (set): unique genres.
    """
    # TODO: for loop over catalog.items(), counters, formatted output
    print("display_catalog_and_stats is not implemented yet")


def search_by_genre(catalog, genre):
    """Find all books of one genre (case-insensitive).

    Args:
        catalog (dict): book records keyed by book_id.
        genre (str): genre to search for.

    Returns:
        list: tuples of (book_id, title, author) for matching books.
    """
    # TODO: loop through the catalog and build the result list
    return []


def view_history(history):
    """Print the borrowing history log.

    Args:
        history (list): entries of (book_id, borrower, action).
    """
    # TODO: for loop with enumerate, handle empty history
    print("view_history is not implemented yet")


def view_genres(genres):
    """Print the unique genres in alphabetical order.

    Args:
        genres (set): unique genres.
    """
    # TODO: sorted(genres), handle empty set
    print("view_genres is not implemented yet")


# ======================================================================
# 5. MENU HANDLERS (connect user input to the core functions)
# ======================================================================
def handle_add_book(catalog, genres, recent):
    """Ask for book details, call add_book(), print the result."""
    # TODO: read_text / read_float, then add_book(...)
    print("Add a book: not implemented yet")


def handle_borrow_book(catalog, history):
    """Ask for ID and borrower name, call borrow_book(), print result."""
    # TODO
    print("Borrow a book: not implemented yet")


def handle_return_book(catalog, history):
    """Ask for ID, call return_book(), print the result."""
    # TODO
    print("Return a book: not implemented yet")


def handle_late_fee():
    """Task 1 calculator: ask for title, overdue days and daily rate.

    Negative days are treated as 0; a negative rate is rejected.
    Prints a formatted summary: title, overdue days, rate, total fine.
    """
    # TODO: read_text, read_int, read_float, calculate_fine, f-string output
    print("Late fee calculator: not implemented yet")


def handle_search(catalog):
    """Ask for a genre, call search_by_genre(), print the matches."""
    # TODO
    print("Search by genre: not implemented yet")


# ======================================================================
# 6. MAIN PROGRAM (menu loop)
# ======================================================================
def main():
    """Run the interactive menu until the user chooses Exit."""
    catalog = {}    # dict: book_id -> record
    history = []    # list: (book_id, borrower, action)
    recent = []     # list: recently added book IDs
    genres = set()  # set: unique genres

    while True:
        print(MENU_TEXT)
        choice = input("Enter your choice (1-9): ").strip()

        if not choice.isdigit():
            print("Error: please enter a number from 1 to 9.")
            continue

        choice = int(choice)

        if choice == 1:
            handle_add_book(catalog, genres, recent)
        elif choice == 2:
            handle_borrow_book(catalog, history)
        elif choice == 3:
            handle_return_book(catalog, history)
        elif choice == 4:
            handle_late_fee()
        elif choice == 5:
            display_catalog_and_stats(catalog, genres)
        elif choice == 6:
            handle_search(catalog)
        elif choice == 7:
            view_history(history)
        elif choice == 8:
            view_genres(genres)
        elif choice == 9:
            print("Thank you for using the Library System. Goodbye!")
            break
        else:
            print("Error: choice must be between 1 and 9.")


if __name__ == "__main__":
    main()
