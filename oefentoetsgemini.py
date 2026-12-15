def merge_counts(inp: list[tuple[str, dict[str, int]]]):
    """
    >>> merge_counts([('nl', {'a': 2, 'b': 1}), ('en', {'a': 3}), ('nl', {'b': 4, 'c': 1})])
    {'nl': {'a': 2, 'b': 5, 'c': 1}, 'en': {'a': 3}}
    """
    result: dict[str, dict[str, int]] = {}
    counts: dict[str, int] = {}
    for tup in inp:
        if tup[0] in result:
            for j in result[tup[0]]:
                for k in tup[1]:
                    if j == k:
                        result[tup[0]].update({j: result[tup[0]][j]} + tup[1][k])
                    else result[tup[0]].update({})