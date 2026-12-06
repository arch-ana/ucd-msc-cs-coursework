import random
from Card import Card

class PileOfCards:
    def __init__(self):
        self.cards = []

    def add_card(self, card): #accepts card or list
        if isinstance(card, Card):
            self.cards.append(card)
        else:
            print("Alert, trying to add a non-card object")

    def add_card_to_bottom(self, card):
        if isinstance(card, Card):
            self.cards.insert(0, card)

    def deal_card(self):
        if (self.cards):
            return self.cards.pop()
        else:
            print("Pile empty")

    def shuffle(self):
        random.shuffle(self.cards)

    def clear_pile(self):
        self.cards = []

    def __len__(self):
        return len(self.cards)

    def __str__(self):
        cards_in_pile = ""
        if self.cards:
            for card in self.cards:
                cards_in_pile += str(card) + "\n"
            return cards_in_pile
        else:
            return f"No cards in pile"