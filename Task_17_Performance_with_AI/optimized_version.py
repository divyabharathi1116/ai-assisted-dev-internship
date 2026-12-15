"""Optimized O(n) duplicate finder using a Python dictionary."""


def find_duplicates_fast(values):
    """Return duplicate values in first-appearance order using a dictionary."""
    counts = {}
    for item in values:
        counts[item] = counts.get(item, 0) + 1

    return [item for item, count in counts.items() if count > 1]


if __name__ == "__main__":
    sample = [4, 2, 7, 2, 9, 4, 1, 7]
    print("Optimized version input:", sample)
    print("Duplicates found:", find_duplicates_fast(sample))
