import os

# One-line entry: the perfect bowl of ramen.
LINE = "Simmer 500ml chicken stock with 1 tbsp miso, 1 tsp soy sauce and grated garlic; cook 100g ramen 2 min, add noodles to broth with chili oil, a 6-minute egg, scallions and corn."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
