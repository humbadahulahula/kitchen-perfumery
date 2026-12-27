"""Print a kitchen-perfumery recipe inspired by a coffee-vanilla scent."""

RECIPE = (
    "Midnight Pantry (inspired-by, not the original formula): 18 g ground coffee, "
    "6 g vanilla pod, 4 g pear peel, 2 g cocoa, 1 g pink pepper, 1 g dried jasmine, "
    "68 g neutral oil. Warm oil to 40C, add all, seal 7 days shaking daily, strain, "
    "cure 14 more days. Patch-test 24h; stop if irritated."
)


def main() -> None:
    # The whole entry is this single printed recipe.
    print(RECIPE)


if __name__ == "__main__":
    main()
