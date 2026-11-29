from PileOfCards import PileOfCards
from Card import red_suits
from Card import black_suits
from Card import faces
from Card import Card

class Deck(PileOfCards):
    def __init__(self, number=1):
        super().__init__()
        for suit in red_suits+black_suits:
            for face in faces:
                self.add_card(Card(suit, face))

        self.cards = self.cards * number