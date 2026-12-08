class History():
    def __init__(self):
        self.stack = list()
    
    def _add_(self, other: 'Room'):
        self.stack.append(other)
    
    def _back_(self):
        if len(self.stack) > 1:
            self.stack.pop()
            return self.stack[-1]
        else:
            retun self.stack[-1]
