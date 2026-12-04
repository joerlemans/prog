class Card:
    def __init__(self, suit: str, value: str) -> None:
        self.suit = suit
        self.value = value
    
    def describe(self):
        return f"{self.value} of {self.suit}"
        