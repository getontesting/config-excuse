import os

LINE = "I added a 400-line config file to print hello world because I'm an AI agent: I don't hardcode the string, I hardcode the 400 assumptions around it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
