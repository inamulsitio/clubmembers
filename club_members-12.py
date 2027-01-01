# === Stage 12: Слияние записей ===
# Project: ClubMembers
from collections import OrderedDict


def merge_records(source, target, keys):
    """Merge two participant records by selecting a winner per key.

    The first value encountered wins for each key. Values in
    ``source`` are preferred over values in ``target`` when both are
    present. Keys are processed in the order given.
    """
    merged = OrderedDict()
    for key in keys:
        source_value = source.get(key)
        target_value = target.get(key)
        if source_value is not None and target_value is not None:
            merged[key] = source_value
        elif source_value is not None:
            merged[key] = source_value
        elif target_value is not None:
            merged[key] = target_value
        else:
            merged[key] = None
    return merged


def merge_participants(left, right, field_names):
    """Return a new participant record combining ``left`` and ``right``.

    Each field is resolved by choosing one value as the winner. When a
    field is missing from both records the result is ``None``.
    """
    common = [name for name in field_names if name in left and name in right]
    return merge_records(left, right, common)


def merge_with_fallback(left, right, field_names, default):
    """Merge participant records, filling missing winners with ``default``.

    For every field the winner from ``left`` takes priority. When both
    records lack the field, or both winners are ``None``, the provided
    ``default`` value is used instead.
    """
    merged = merge_records(left, right, field_names)
    result = OrderedDict()
    for key in field_names:
        winner = merged.get(key)
        result[key] = winner if winner is not None else default
    return result


if __name__ == "__main__":
    member_a = {
        "name": "Alice",
        "role": "member",
        "joined_on": "2023-01-15",
        "status": "active",
    }
    member_b = {
        "name": "Bob",
        "role": "admin",
        "joined_on": "2022-06-01",
        "status": "inactive",
    }

    combined = merge_participants(member_a, member_b,
                                  ["name", "role", "joined_on", "status"])
    print("First-winner merge:", dict(combined))

    fallback = merge_with_fallback(member_a, member_b,
                                   ["name", "role", "joined_on", "status"],
                                   "pending")
    print("Fallback merge:    ", dict(fallback))
