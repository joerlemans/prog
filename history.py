class History():
    def __init__(self):
        self.stack = list()
    
    def _add_(self, other: 'Room'):
        self.stack.append(other)
    
    def _back_(self):
        self.stack.pop()
        if len(self.stack) != 0:
            return self.stack[-1]
        else
        