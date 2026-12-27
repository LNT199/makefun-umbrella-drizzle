entry = "Daniel, I survived a hundred drizzles while you called each one 'just a drizzle,' so today I believed you and flipped inside out over your interview suit."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
