 # TODO: Algorithm B (return)
    #   not found -> error | already available -> error
    #   else available = True, borrower = None,
    #   history.append((book_id, borrower, "RETURNED"))
    #return False, "return_book is not implemented yet"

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