class Room():
    def __init__(self, s_description, l_discription):
        self.s_description = s_description
        self.l_discription = l_discription
        self.visited = False
    
    def set_visited(self):
        self.visited = True
        return
    
    def description(self):
        return self.s_description if self.visited == True else self.l__description

