class Point():
    def __init__(self, int1: int, int2: int) -> None:
        self.int1 = int1
        self.int2 = int2

class LineSegment():
    def __init__(self, point1: 'Point', point2 : 'Point') -> None:
        self.point1 = point1
        self.point2 = point2
    
    def slope(self) -> float:
        return abs(self.point1.int2 - self.point2.int2) / abs(self.point1.int1 - self.point2.int1)
    
    def length(self) -> float:
        return float(((abs(self.point1.int2 - self.point2.int2))**2 + (abs(self.point1.int1 - self.point2.int1))**2)**0.5)
    
if __name__ == '__main__':

    segment = LineSegment(Point(1, 1), Point(3, 2))
    print(segment.slope())  # <- 0.5
    print(segment.length()) # <- 2.23606797749979