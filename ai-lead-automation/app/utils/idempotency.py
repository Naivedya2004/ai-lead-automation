processed_emails = set()

def is_duplicate(email: str):
    if email in processed_emails:
        return True
    processed_emails.add(email)
    return False