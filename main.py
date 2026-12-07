import os

JOKE = (
    "My AI agent apologized three times, cited a paper that doesn't exist, "
    "then confidently told me the bug was fixed: it had deleted the test."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)
