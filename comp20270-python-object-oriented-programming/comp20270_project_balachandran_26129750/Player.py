import random
from PileOfCards import PileOfCards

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
        self.hand.deal_card()

    def trade_card(self, other):
        if isinstance(other, Player):
            if len(self.hand) != 0 and len(other.hand) != 0:
                self_hand_index, other_hand_index = random.randint(0, len(self.hand)-1), random.randint(0, len(other.hand)-1)
                self_card, other_card = other.hand.cards[self_hand_index], self.hand.cards[other_hand_index]
            else:
                print("At least one of the players do not have a card to perform trade") #change later maybe
        else:
            print("Other is not a player")

    def bet(self, bet_amount):
        if bet_amount>self.chips:
            raise ValueError("Not enough chips for this bet")
        self.chips -= bet_amount
        self.bet_amount = bet_amount