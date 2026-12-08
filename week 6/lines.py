class Point:
    """
    >>> p = Point(1, 2)
    >>> p.int1
    1
    >>> p.int2
    2
    """
    def __init__(self, int1: int, int2: int) -> None:
        self.int1 = int1
        self.int2 = int2


class LineSegment:
    """
    >>> p1 = Point(1, 1)
    >>> p2 = Point(3, 2)
    >>> seg = LineSegment(p1, p2)
    >>> seg.slope()
    0.5
    >>> seg.length()
    2.23606797749979
    """
    def __init__(self, point1: 'Point', point2: 'Point') -> None:
        self.point1 = point1
        self.point2 = point2
    
    def slope(self) -> float:
        dy = abs(self.point1.int2 - self.point2.int2)
        dx = abs(self.point1.int1 - self.point2.int1)
        return dy / dx
    
    def length(self) -> float:
        dy = abs(self.point1.int2 - self.point2.int2)
        dx = abs(self.point1.int1 - self.point2.int1)
        return float((dy ** 2 + dx ** 2) ** 0.5)


if __name__ == '__main__':
    import doctest
    doctest.testmod()

    segment = LineSegment(Point(1, 1), Point(3, 2))
    print(segment.slope())  # <- 0.5
    print(segment.length()) # <- 2.23606797749979