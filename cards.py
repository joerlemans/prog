class Card:
    def __init__(self, value: str, suit: str) -> None:
        self.suit = suit
        self.value = value
    
    def describe(self):
        return f"{self.value} of {self.suit}"

class Deck:
    def __init__(self):
    
    
if __name__ == "__main__":
    card = Card("Ace", "spades")
    print(card.describe())

