import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I needed 400 lines of config to make sure hello world reaches prod, and exactly one of them to make it say it.\n")
