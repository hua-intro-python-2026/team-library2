#making a function with the rules for library loaning system
#When a student borrows a book they are allowed to keep it for up to 14 days

def is_late(days_kept, allowed_days):
    if days_kept >= allowed_days:
        return True
    else:
        return False


