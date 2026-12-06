import random
from PileOfCards import PileOfCards
from Card import Card

class Player():
    def __init__(self, name, tactic = "Random", chips = 0):
        self.name = name
        self.score = 0 
        self.hand = PileOfCards()
        self.tactic = tactic
        self.chips = chips
        self.bet_amount = 0

    def add_to_hand(self, card):
        self.hand.add_card(card)

    def play_from_hand(self): #just 'plays' the top card, no other strategy involved
        return self.hand.deal_card()

    def add_to_bottom_of_hand(self, card):
        if isinstance(card, Card):
            self.hand.add_card_to_bottom(card)

    def hand_empty(self):
        return len(self.hand) == 0

    def bet(self, bet_amount):
        if bet_amount>self.chips:
            raise ValueError("Not enough chips for this bet")
        self.chips -= bet_amount
        self.bet_amount = bet_amount