import os

LINE = "Santa said the reindeer were full, so I ate the last cookie to take one for the team."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
