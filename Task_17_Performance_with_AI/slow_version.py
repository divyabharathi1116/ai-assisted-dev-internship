"""Deliberately slow O(n^2) duplicate finder using nested loops."""


def find_duplicates_slow(values):
    """Return duplicate values in first-appearance order using nested loops."""
    duplicates = []
    length = len(values)

    for i in range(length):
        for j in range(i + 1, length):
            if values[i] == values[j] and values[i] not in duplicates:
                duplicates.append(values[i])

    return duplicates


if __name__ == "__main__":
    sample = [4, 2, 7, 2, 9, 4, 1, 7]
    print("Slow version input:", sample)
    print("Duplicates found:", find_duplicates_slow(sample))
