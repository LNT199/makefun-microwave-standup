"""Print a polite office microwave sign asking people to cover their soup."""

ENTRY = "Please cover your soup, darling: anything that reaches the ceiling gets signed, dated, and read aloud at Friday's standup."

print(ENTRY)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(ENTRY)
except OSError:
    pass
