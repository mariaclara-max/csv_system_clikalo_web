from datetime import datetime

def write_log(path, text):
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | {text}\n")