class History():
    def __init__(self) -> None:
        self.stack = list()
    
    def _add_(self, other: 'Room') -> None:
        self.stack.append(other)
    
    def _back_(self) -> other: 'Room':
        if len(self.stack) > 1:
            self.stack.pop()
        return self.stack[-1]

