class Room():
    """
    
    """
    def __init__(self, s_description, l_description):
        self.s_description = s_description
        self.l_description = l_description
        self.visited = False
        self.connections = dict()
    
    def set_visited(self):
        self.visited = True
        return
    
    def description(self):
        return self.s_description if self.visited == True else self.l__description
    
    def add_connection(self, direction, other: 'Room'):
        self.connections.update({direction: other})
        return
    
    def has_connection(self, direction):
        return True if direction in self.connections else False
    
    def get_connection(self, direction):
        if has_connection(self, direction) == True:
            room = self.connections[direction]
        return room

