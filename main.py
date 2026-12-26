import os

ENTRY = "Simmer pork bones, ginger and garlic 4 hours, season with soy, mirin and sesame oil, cook fresh noodles 90 seconds, top with egg, scallions and chili crisp—warm the bowl first."

assert "\n" not in ENTRY
assert len(ENTRY) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
