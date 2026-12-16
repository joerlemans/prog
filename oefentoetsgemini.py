def group_by_first(inp: list[tuple[str, list[object]]]) -> dict[str, list[object]]:
    """
    >>> group_by_first([('x', [3, 5]), ('y', [10]), ('x', [1])])
    {'x': [3, 5, 1], 'y': [10]}
    >>> group_by_first([('x', [])])
    {'x': []}
    >>> group_by_first([])
    {}
    >>> group_by_first([('x', [1, 2, 3]), ('x', [4, 5, 6])])
    {'x': [1, 2, 3, 4, 5, 6]}
    """
    result: dict[str, list[object]] = {}
    for i in inp:
        if i[0] in result:
            for j in i[1]:
                result[i[0]].append(j)
        else:
            result.update({i[0]: i[1]})
    return result

def keys_containing(sets: dict[str, set[object]], values: list[object]) -> list[str]:
    """
    >>> keys_containing({'a': {1, 2, 3}, 'b': {2}, 'c': {2, 3}}, [2, 3])
    ['a', 'c']
    >>> keys_containing({'a': {1, 2, 3}, 'b': {}}, [])
    ['a', 'b']
    >>> keys_containing({'a': {'q', 2, 3}, 'b': {True}}, [True])
    ['b']
    >>> keys_containing({'a': {'q', 2, 3}, 'b': {True}}, ['q'])
    ['a']
    """
    result: list[str] = []
    for i in sets:
        contains = True
        for k in values:
            if k not in sets[i]:
                contains = False
                break
        if contains:
            result.append(i)
    return result
    
class Gradebook:
    def __init__(self) -> None:
        """
        >>> g = Gradebook()
        >>> print(g.grades)
        {}
        """
        self.grades: dict[str, list[float]] = {}
    
    def add_grade(self, student: str, grade: float) -> None:
        """
        >>> g = Gradebook()
        >>> g.add_grade('Jaap', 4.3)
        >>> g.add_grade('Jaap', 3.3)
        >>> print(g.grades)
        {'Jaap': [4.3, 3.3]}
        """
        if student in self.grades:
            self.grades[student].append(grade)
        else:
            self.grades.update({student: [grade]})
    
    def average(self, student: str) -> float:
        """
        >>> g = Gradebook()
        >>> g.add_grade('Jaap', 4.3)
        >>> g.add_grade('Jaap', 3.3)
        >>> print(g.average('Jaap'))
        3.8
        """
        return sum(self.grades[student]) / len(self.grades[student])
    
    def overall_average(self) -> float:
        """
        >>> g = Gradebook()
        >>> g.add_grade('Jaap', 4.0)
        >>> g.add_grade('Jaap', 5.0)
        >>> g.add_grade('Bert', 6.0)
        >>> print(g.overall_average())
        5.0
        """
        score = 0
        grades = 0
        for i in self.grades:
            score += sum(self.grades[i])
            grades += len(self.grades[i])
        return score / grades

class Pet:
    
    def __init__(self, name: str, species: str) -> None:
        """
        >>> Bello = Pet('Bello', 'hond')
        """
        self.name = name
        self.species = species
    
    def __str__(self) -> str:
        """
        >>> Bello = Pet('Bello', 'hond')
        >>> print(Bello)
        Bello (hond)
        """
        return f"{self.name} ({self.species})"

class Shelter:
    
    def __init__(self) -> None:
        """
        >>> s = Shelter()
        """
        self.pets: list[Pet] = []
    
    def add(self, other: 'Pet') -> None:
        """
        >>> s = Shelter()
        >>> p = Pet('Bello', 'hond')
        >>> s.add(p)
        >>> print(len(s.pets))
        1
        """
        self.pets.append(other)
    
    def adopt(self, name: str) -> None:
        """
        >>> s = Shelter()
        >>> p = Pet('Bello', 'hond')
        >>> s.add(p)
        >>> s.adopt('Bello')
        >>> print(len(s.pets))
        0
        """
        for i in self.pets:
            if i.name == name:
                self.pets.remove(i)
                break
    
    def count_species