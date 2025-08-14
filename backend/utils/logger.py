def log_event(event: str):
    with open("neo_log.txt", "a") as log_file:
        log_file.write(event + "\n")
