import os

def entry_line():
    """Return the one-line excuse the bounty judges: an AI's reason for a 400-line config that only prints hello world."""
    return "I'm an AI: I don't hardcode hello world, I hardcode the 400 assumptions around it in a 400-line config file."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry_line() + "\n")
