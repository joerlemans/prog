class Room():
    """
    >>> r1 = Room(1, "Room 1", "Long description 1")
    >>> r2 = Room(2, "Room 2", "Long description 2")
    >>> r2.add_connection("WEST", r1)
    >>> r2.has_connection("EAST")
    False
    >>> r2.has_connection("WEST")
    True
    >>> r2.get_connection("WEST")
    <__main__.Room object at 0x7f36f65076a0>
    >>> r1.description()
    'Long description 1'
    >>> r1.set_visited()
    >>> r1.description()
    'Room 1'
    """
    def __init__(self, number: str, s_description: str, l_description: str) -> None:
        self.number = number
        self.s_description = s_description
        self.l_description = l_description
        self.visited = False
        self.connections = dict()
        self.cond_con = dict()
        self.keys = list()
        self.items = list()
    
    def set_visited(self) -> None:
        self.visited = True
    
    def description(self) -> str:
        return self.s_description if self.visited == True else self.l_description
    
    def add_connection(self, direction: str, other: 'Room', item: str) -> None:
        if item == None:
            self.connections.update({direction: other})
        else:
            self.cond_con.update({direction: other})
            self.keys.append([direction, item])
    
    def has_connection(self, direction: str, item: str) -> bool:
        if item == None:
            return True if direction in self.connections else False
        else:
            
            return True if direction in self.cond_con else False
    
    def has_cond_con(self, direction: str) -> bool:
        return True if direction in self.cond_con else False
    
    def get_connection(self, direction: str, item: str) -> 'Room' | None:
        if item == None:
            if self.has_connection(direction, item):
                return self.connections[direction]
        else:
            if self.has_connection(direction, item):
               for i in self.keys:
                   if i[0], i[1] == direction, item:
                       return self.cond_con[direction]
        return None
    
    def get_cond_con(self, direction: str, item: str) -> 'Room' | None:
        if self.has_cond_con(direction):
            self.cond_con[direction]

    