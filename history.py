class History():
    def __init__(self, start):
        self.stack = list(start)
    
    def _add_(self, room):
        self.stack.append(room)
        return
    
    def _back_(self):
        self.stack.pop()
        