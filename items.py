class Items():
    def __init__(self, item: str, description: str) -> None:
        self.item = item
        self.description = description
    
    def _str_(self) -> str:
        return f"{self.item}: {self.description}"