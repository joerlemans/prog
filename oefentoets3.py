def group_by_first(inpt: tuple) -> dict(str, list(object)):
    """
    >>> group_by_first([('x', [3, 5]), ('y', [10]), ('x', [1])])
    {'x': [3, 5, 1], 'y': [10]}
    >>> group_by_first([('z', []), ('z', [])])
    {'z': []}
    >>> group_by_first([('a', [1, 2, 3]), ('b', [3, 6])])
    {'a': [1, 2, 3], 'b': [3, 6]}
    >>> group_by_first([])
    {}
    """
    result = dict()
    for i in inpt:
        if i[0] in result:
            new = result[i[0]]
            for j in i[1]:
                new.append(j)
            result.update({i[0]: new})
        else:
            result.update({i[0]: i[1]})
    return result
    
group_by_first([('x', [3, 5]), ('y', [10]), ('x', [1])])

def keys_containing(dicti: dict(str, set), values: list(int)) -> list(str):
    """
    >>> keys_containing({'a', {1, 2, 3}})
    """