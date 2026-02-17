def log_message(filename, message):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(message + "\n")
