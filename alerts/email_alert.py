def load_recipients(file_path="alert_emails.txt"):
    try:
        with open(file_path, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []

recipients = load_recipients()
