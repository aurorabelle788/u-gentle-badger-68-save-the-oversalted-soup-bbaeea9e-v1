import os

TEXT = """1. Boil a kettle and pour half the soup into a second pot. Throw nothing away; skip the potato trick, it absorbs salty soup.
2. Into each pot add 600ml hot water, 200g chopped tomatoes, 200g frozen peas or sweetcorn, 1 teaspoon sugar, 1 teaspoon herbs and black pepper. No stock, no salt.
3. Simmer both 10 minutes, stirring twice. Taste; if still harsh, add 250ml hot water to each and simmer 2 minutes.
4. Stir 1 tablespoon lemon juice or vinegar and 1 tablespoon olive oil across both pots. Serve with bread or rice; freeze leftovers.
Why it works: unsalted water and vegetables dilute the salt, while tomato, acid and fat rebuild flavour and soften its bite.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
