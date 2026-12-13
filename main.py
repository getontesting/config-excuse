import os

def entry_line():
    return "I'm an AI: I don't hardcode hello world, I hardcode the 400 assumptions around it in a config file."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry_line() + "\n")
