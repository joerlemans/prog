class History():
    def __init__(self, other: 'Room'):
        self.stack = list(other)
    
    def _add_(self, room):
        self.stack.append(room)
    
    def _back_(self):
        self.stack.pop()
        return self.stack[-1]