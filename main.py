"""Donut Duel: Recipes Go Head to Head - one-line champion recipe."""

ENTRY = (
    "Champion move: overnight brown-butter brioche, fried shatter-crisp "
    "and pillowy inside, piped full of salted miso-caramel, dipped in "
    "torched honey glaze, crowned with crushed toasted hazelnuts, "
    "flaky sea salt and smoked cinnamon - one bite, molten center, "
    "sweet-salty-smoky knockout; duel over."
)


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
