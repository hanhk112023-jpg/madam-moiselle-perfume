#!/usr/bin/env python3
"""Inspired-by Madam Moiselle perfume recipe, crash-safe entry writer."""
import os

TEXT = (
    "Madam Moiselle clone, 30ml: 24ml alcohol + oils (ml): bergamot "
    "2.2, orange 1.2, mandarin .8, orange blossom .6; rose 1.4, "
    "jasmine 1, ylang-ylang .5, mimosa .4; patchouli .7, musk .5, vanilla "
    ".4, vetiver .3, tonka .3, opoponax .2. Rest dark 3-4wk, shake wk1, "
    "filter, patch-test."
)


def main():
    print(TEXT)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
            os.chmod(parent, 0o755)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
