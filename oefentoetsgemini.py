def merge_counts(inp: list[tuple[str, dict[str, int]]]):
    """
    >>> merge_counts([('nl', {'a': 2, 'b': 1}), ('en', {'a': 3}), ('nl', {'b': 4, 'c': 1})])
    {'nl': {'a': 2, 'b': 5, 'c': 1}, 'en': {'a': 3}}
    """
    ik merk dat het zijn tol begint te nemen.