class Point():
    
    def __init__(self, x: int, y: int) -> None:
        """
        >>> p1 = Point(2, 3)
        >>> p2 = Point(5, -1)
        """
        self.x = x
        self.y = y
    
    def __str__(self) -> str:
        """
        >>> p1 = Point(2, 3)
        >>> p2 = Point(5, -1)
        >>> p3 = p1 + p2
        >>> print(p3)
        (7, 2)
        """
        return f"({self.x}, {self.y})"
    
    def __add__(self, other: 'Point') -> 'Point':
        """
        >>> p1 = Point(2, 3)
        >>> p2 = Point(5, -1)
        >>> p3 = p1 + p2
        """
        x2 = self.x + other.x
        y2 = self.y + other.y
        return Point(x2, y2)
    
    def distance_to(self, other: 'Point') -> float:
        """
        >>> p1 = Point(2, 3)
        >>> p2 = Point(5, -1)
        >>> p3 = p1 + p2
        >>> print(p1.distance_to(p2))
        5.0
        """
        dx = other.x - self.x
        dy = other.y - self.y
        return float((dx**2 + dy**2)**0.5)

if __name__ == '__main__':
    p1 = Point(2, 3)
    p2 = Point(5, -1)
    p3 = p1 + p2
    print(p3)  # Point(7, 2)

    print(p1.distance_to(p2))  # afstand tussen p1 en p2