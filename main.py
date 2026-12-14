def count_items(items: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts

words = ['apple', 'banana', 'carrot', 'banana']
items = count_items(words)
print(items)