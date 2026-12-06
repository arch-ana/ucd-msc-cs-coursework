import random
import yaml
from Card import Card
from Card import faces
from Card import red_suits
from Card import black_suits
from PileOfCards import PileOfCards
from Deck import Deck
from Player import Player

card_value = {"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J":11, "Q":12, "K":13, "A":14}

def winning_card(card_1, card_2):
    if card_value[card_1.face]>card_value[card_2.face]:
        return card_1
    return card_2

def play_game():

    #set up deck
    war_deck = Deck()
    war_deck.shuffle()

    #two players
    player1 = Player(name = "Rish")
    player2 = Player(name = "Anandita")

    while war_deck:
    player1.add_to_hand(war_deck.deal_card())
    player2.add_to_hand(war_deck.deal_card())

    #when both players have cards, game keeps going on
    while (len(player1.hand) > 0) and (len(player2.hand) > 0):

    card_played_p1 = [player1.play_from_hand()]
    print("cardplayedp1:", str(card_played_p1[0]))
    card_played_p2 = [player2.play_from_hand()]
    print("cardplayedp2:", str(card_played_p2[0]))

    #while last card played have the same face, we remain at war (check for empty hand)
    while card_played_p1[-1].face == card_played_p2[-1].face:
        print("War")
        if (len(player1.hand) < 2):
            print("player 1 does not have cards")
            player2.add_to_bottom_of_hand(player1.play_from_hand()) #player 2 wins
            card_played_p1, card_played_p2 = [], []
            break
        if (len(player2.hand) < 2):
            print("player 2 does not have cards")
            player1.add_to_bottom_of_hand(player2.play_from_hand()) #player 1 wins
            card_played_p1, card_played_p2 = [], []
            break
        
        for x in range(2):
            card_played_p1.append(player1.play_from_hand())
            card_played_p2.append(player2.play_from_hand())

        print("player 1 cards")
        for card in card_played_p1:
            print(card)
        print("player 2 cards")
        for card in card_played_p2:
            print(card)
        print("**************")

    if card_played_p1 and card_played_p2:
        combined = card_played_p1+card_played_p2
        random.shuffle(combined)
        if winning_card(card_played_p1[-1], card_played_p2[-1]) == card_played_p1[-1]:
            for card in combined:
                player1.add_to_bottom_of_hand(card)
        else:
            for card in combined:
                player2.add_to_bottom_of_hand(card)

    card_played_p1, card_played_p2 = [], []

    if len(player1.hand)>0:
    winner = player1.name
    else:
    winner = player2.name

    print("Winner is", winner)

play_game()



