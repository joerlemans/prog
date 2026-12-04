import random

class Card():
    def __init__(self, value: str, suit: str) -> None:
        """
        >>> new_card = Card("Ace", "spades")
        >>> new_card2 = Card("K", "Diamonds")
        """
        self.suit = suit
        self.value = value
    
    def description(self) -> str:
        """
        >>> new_card = Card("Ace", "spades")
        >>> new_card2 = Card("K", "Diamonds")
        >>> print(new_card.description())
        Ace of spades
        >>> print(new_card2.description())
        K of Diamonds
        """
        return f"{self.value} of {self.suit}"

class Deck():
    def __init__(self) -> None:
        """
        >>> new_deck = Deck()
        """
        self._suits = ['Hearts','Diamonds','Clubs','Spades']
        self._values = ['A','2','3','4','5','6','7','8','9','10','J','Q','K']
        _cards = []
        for i in self._suits:
            for j in self._values:
                _cards.append(Card(j, i))
        self._cards = _cards
    
    def description(self) -> str:
        """
        >>> new_deck = Deck()
        >>> print(new_deck.description())
        52 cards in the deck
        """
        return f"{len(self._cards)} cards in the deck"
    
    def shuffle(self) -> None:
        """
        >>> new_deck = Deck()
        >>> new_deck.shuffle()
        """
        return random.shuffle(self._cards)
    
    def deal(self) -> 'Card':
        """
        >>> new_deck = Deck()
        >>> card = new_deck.deal()
        >>> print(card.description())
        K of Spades
        """
        return self._cards.pop()
        
    
if __name__ == "__main__":
    new_card = Card("Ace", "spades")
    print(new_card.description())
    new_deck = Deck()
    new_deck.shuffle()
    card = new_deck.deal()
    print(card.description())
    print(new_deck.description())
    
    

