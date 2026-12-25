import os

ENTRY = "Simmer 600ml chicken stock 12 min with ginger, garlic, kombu; whisk 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil; boil ramen 90 sec; top ajitama, chashu, scallions; drizzle black-garlic oil last."

assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(len(ENTRY))
