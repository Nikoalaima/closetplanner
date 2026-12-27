# === Stage 16: Топ записей ===
# Project: ClosetPlanner
from collections import Counter


def top_n_by_attribute(items, attribute, n=1):
    """Return the top N items from a list, ranked by a chosen attribute.

    Args:
        items: iterable of records (dicts or objects).
        attribute: name of the field to rank by.
        n: how many leading records to return.

    Returns:
        a list of the N most frequent records, in descending order.
    """
    if n <= 0:
        return []
    if not items:
        return []

    counts = Counter()
    for item in items:
        value = getattr(item, attribute, None)
        if value is None:
            continue
        counts[value] += 1

    ordered = counts.most_common(n)

    result = []
    for value, _ in ordered:
        for item in items:
            if getattr(item, attribute, None) == value:
                result.append(item)
                break

    return result


def top_n_by_numeric(items, attribute, n=1):
    """Return the top N items ranked by a numeric attribute.

    Args:
        items: iterable of records (dicts or objects).
        attribute: name of the numeric field to rank by.
        n: how many leading records to return.

    Returns:
        a list of the N records with the highest values, descending.
    """
    if n <= 0:
        return []
    if not items:
        return []

    scored = [(getattr(item, attribute, None), item) for item in items]
    scored = [(value, item) for value, item in scored if value is not None]

    if not scored:
        return []

    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in scored[:n]]
