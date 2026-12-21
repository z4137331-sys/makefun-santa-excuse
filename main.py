import os

LINE = "Sorry I'm late. The reindeer unionized, the sleigh forced a software update, and someone left out oat milk. Oat milk, Kevin."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
