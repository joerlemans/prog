class Country():
    """
    >>> canada = Country('Canada', 34482779, 9984670)
    >>> print(canada.name)
    Canada
    >>> print(canada.population)
    34482779
    >>> print(canada.area)
    9984670
    >>> usa = Country('United States of America', 313914040, 9826675)
    >>> print(canada.is_larger(usa))
    True
    >>> print(canada.population_density())
    3.4535722262227995
    >>> usa = Country('United States of America', 313914040, 9826675)
    >>> print(usa)
    United States of America has a population of 313914040 and is 9826675 square km.
    """
    def __init__(self, name, population, area):
        """
        >>> canada = Country('Canada', 34482779, 9984670)
        >>> print(canada.name)
        Canada
        >>> print(canada.population)
        34482779
        >>> print(canada.area)
        9984670
        """
        self.name = name
        self.population = population
        self.area = area
    
    def is_larger(self, other: 'Country'):
        """
        >>> canada = Country('Canada', 34482779, 9984670)
        >>> usa = Country('United States of America', 313914040, 9826675)
        >>> print(canada.is_larger(usa))
        True
        """
        return self.area > other.area
    
    def population_density(self):
        """
        >>> canada = Country('Canada', 34482779, 9984670)
        >>> print(canada.population_density())
        3.4535722262227995
        """
        return self.population / self.area
    
    def __str__(self):
        """
        >>> usa = Country('United States of America', 313914040, 9826675)
        >>> print(usa)
        United States of America has a population of 313914040 and is 9826675 square km.
        """
        return f"{self.name} has a population of {self.population} and is {self.area} square km."
        
if __name__ == '__main__':

    canada = Country('Canada', 34482779, 9984670)
    print(canada.name)
    print(canada.population)
    print(canada.area)

    usa = Country('United States of America', 313914040, 9826675)
    print(canada.is_larger(usa)) # geeft True

    print(canada.population_density())

    usa = Country('United States of America', 313914040, 9826675)
    print(usa)