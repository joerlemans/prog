# Schrijf hier je code voor deel 2.
# Maak deze alleen als je de tussentoets gehaald hebt, of echt klaar met deel 1.
def group_by_first(inpt: list[tuple[str, list[object]]]) -> dict[str, list[object]]:
    """
    >>> group_by_first([('x', [3, 5]), ('y', [10]), ('x', [1])])
    {'x': [3, 5, 1], 'y': [10]}
    >>> group_by_first([('z', []), ('z', [])])
    {'z': []}
    >>> group_by_first([('a', [1, 2, 3]), ('b', [3, 6])])
    {'a': [1, 2, 3], 'b': [3, 6]}
    >>> group_by_first([])
    {}
    >>> group_by_first([('x', [3, 5]), ('y', [10]), ('x', [1])])
    {'x': [3, 5, 1], 'y': [10]}
    >>> group_by_first([])
    {}
    >>> group_by_first([('a', [])])
    {'a': []}
    >>> group_by_first([('a', ['p']), ('b', [True]), ('a', [2.5, 'q'])])
    {'a': ['p', 2.5, 'q'], 'b': [True]}
    """
    result: dict[str, list[object]] = {}
    for i in inpt:
        if i[0] in result:
            new = result[i[0]]
            for j in i[1]:
                new.append(j)
            result.update({i[0]: new})
        else:
            result.update({i[0]: i[1]})
    return result
    

def keys_containing(dicti: dict[str, set[object]], values: list[int]) -> list[str]:
    """
    >>> keys_containing({'a': {1, 2, 3}, 'b': {2}, 'c': {2, 3}}, [2, 3])
    ['a', 'c']
    >>> keys_containing({'a': {1}}, [])
    ['a']
    >>> keys_containing({'a': {}}, [])
    ['a']
    >>> keys_containing({'a': {2, 5}, 'b': {4, 8}}, [1, 7])
    []
    >>> keys_containing({'a': {1, 2,3}, 'b': {2}, 'c': {2, 3}},[2, 3])
    ['a', 'c']
    >>> keys_containing({}, [2])
    []
    >>> keys_containing({'a': set(), 'b': {'x'}}, [])
    ['a', 'b']
    >>> keys_containing({'a': {'x'}, 'b': {'x', 'y'}}, ['y', 'x'])
    ['b']
    >>> keys_containing({'a': {1}, 'b': {2}}, [3])
    []
    """
    result: list[str] = []
    for i in dicti:
        match = True
        for j in values:
            if j not in dicti[i]:
                match = False
        if match:
            result.append(i)
    return result

class Gradebook:
    
    def __init__(self) -> None:
        """
        >>> g = Gradebook()
        >>> g.grades
        {}
        """
        self.grades: dict[str, list[float]] = {}
    
    def add_grade(self, student: str, grade: float) -> None:
        """
        >>> grade = Gradebook()
        >>> grade.add_grade('Henk', 9.5)
        >>> grade.add_grade('Henk', 7.3)
        >>> grade.add_grade('Piet', 3.2)
        >>> g = Gradebook()
        >>> g.add_grade('Alice', 7.5)
        >>> g.add_grade('Alice', 8.0)
        >>> g.add_grade('Bob', 6.0)
        >>> g.grades
        {'Alice': [7.5, 8.0], 'Bob': [6.0]}
        """
        if student in self.grades:
            self.grades[student].append(grade)
        else:
            self.grades.update({student: [grade]})
    
    def average(self, student: str) -> float:
        """
        >>> grade = Gradebook()
        >>> grade.add_grade('Henk', 10.0)
        >>> grade.add_grade('Henk', 8.0)
        >>> grade.add_grade('Piet', 7.0)
        >>> grade.average('Henk')
        9.0
        >>> g = Gradebook()
        >>> g.add_grade('Bob', 6.0)
        >>> g.add_grade('Bob', 7.0)
        >>> g.average('Bob')
        6.5
        """
        if self.grades[student]:
            som = 0
            for i in self.grades[student]:
                som += i
            return som / len(self.grades[student])
    
    def overall_average(self) -> float:
        """
        >>> grade = Gradebook()
        >>> grade.add_grade('Henk', 10.0)
        >>> grade.add_grade('Henk', 8.0)
        >>> grade.add_grade('Piet', 0.0)
        >>> grade.overall_average()
        6.0
        >>> g = Gradebook()
        >>> g.add_grade('Alice', 7.0)
        >>> g.add_grade('Bob', 5.0)
        >>> g.add_grade('Bob', 9.0)
        >>> g.overall_average()
        7.0
        """
        som = 0
        amount = 0
        for i in self.grades:
            for j in self.grades[i]:
                som += j
            amount += len(self.grades[i])
        return som / amount

class Pet:
    
    def __init__(self, name: str, species: str) -> None:
        """
        >>> p = Pet('Bello', 'hond')
        >>> p.name
        'Bello'
        >>> p.species
        'hond'
        """
        self.name = name
        self.species = species
    
    def __str__(self) -> str:
        """
        >>> hond = Pet('Bello', 'hond')
        >>> print(hond)
        Bello (hond)
        """
        return f"{self.name} ({self.species})"
    
class Shelter:
    
    def __init__(self) -> None:
        self.pets: list[Pet] = list()
        
    def add(self, other: 'Pet') -> None:
        """
        >>> hond = Pet('Bello', 'hond')
        >>> shelter = Shelter()
        >>> shelter.add(hond)
        """
        self.pets.append(other)
    
    def adopt(self, name: str) -> None:
        """
        >>> hond = Pet('Bello', 'hond')
        >>> shelter = Shelter()
        >>> shelter.add(hond)
        >>> shelter.adopt('Bello')
        >>> shelter.adopt('Bruno')
        >>> s = Shelter()
        >>> s.add(Pet('Bello', 'hond'))
        >>> s.add(Pet('Minoes', 'kat'))
        >>> s.adopt('Bello')
        >>> len(s.pets)
        1
        >>> print(s.pets[0])
        Minoes (kat)
        >>> s.adopt('Rex')
        >>> len(s.pets)
        1
        """
        for i in self.pets:
            if i.name == name:
                self.pets.remove(i)
    
    def count_species(self, species: str) -> int:
        """
        >>> hond = Pet('Bello', 'hond')
        >>> hond2 = Pet('Bruno', 'hond')
        >>> shelter = Shelter()
        >>> shelter.add(hond)
        >>> shelter.add(hond2)
        >>> shelter.count_species('hond')
        2
        """
        count = 0
        for i in self.pets:
            if i.species == species:
                count += 1
        return count

class Team:
    
    def __init__(self, name: str, results: list[tuple]) -> None:
        """
        >>> t = Team('Ajax', [(2, 1), (0, 0)])
        >>> t.name
        'Ajax'
        >>> t.results
        [(2, 1), (0, 0)]
        """
        self.name = name
        self.results = results
    
    def points(self) -> int:
        """
        >>> ams = Team('ams', [(1, 2), (3, 1), (0, 0)])
        >>> ams.points()
        4
        """
        points = 0
        for i in self.results:
            if i[0] > i[1]:
                points += 3
            elif i[0] == i[1]:
                points += 1
        return points
    
    def goal_difference(self) -> int:
        """
        >>> ams = Team('ams', [(1, 2), (3, 1), (0, 0)])
        >>> ams.goal_difference()
        1
        """
        goals = 0
        for i in self.results:
            goals += i[0] - i[1]
        return goals
    
    def better_than(self, other: 'Team') -> bool:
        """
        >>> ams = Team('ams', [(1, 2), (3, 1), (0, 0)])
        >>> roffa = Team('roffa', [(1, 2), (3, 1), (0, 0)])
        >>> ams.better_than(roffa)
        False
        >>> ajax = Team('Ajax', [(2, 1), (0, 0)])
        >>> psv = Team('PSV', [(1, 0), (1, 1)])
        >>> az = Team('AZ', [(1, 1), (1, 1)])
        >>> ajax.better_than(az)
        True
        >>> az.better_than(ajax)
        False
        >>> ajax.better_than(psv)
        False
        >>> psv.better_than(ajax)
        False
        >>> Team('FC Utrecht', [(5, 0), (1, 1)]).better_than(ajax)
        True
        """
        if self.points() > other.points():
            return True
        elif self.points() == other.points():
            if self.goal_difference() > other.goal_difference():
                return True
            else:
                return False
        else:
            return False
