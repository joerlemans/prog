class Card:
    def __init__(self, suit: str, value: str) -> None:
        self.suit = suit
        self.value = value
    
    def describe(self):
        return f"{self.value} of {self.suit}"

if __name__ == "__main__":
    card = Card("Ace", "spades")
    print(card.describe())