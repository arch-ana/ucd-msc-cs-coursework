## a greedy strategy that chooses the valid move of highest (immediate) value

from Player import Player
from Deck import Deck
from Card import Card
import random
from Game import compare_cards

def highest_card(card_list, leading_card, trump_card):

    ##validity test
    for card in card_list:
        if not isinstance(card, Card):
            raise TypeError
    if not isinstance(leading_card, Card) or (not isinstance(trump_card, Card)):
        raise TypeError

    #no card chosen yet
    highest_card = None
    for card in card_list:
        if highest_card is None or compare_cards(highest_card, card, leading_card.suit, trump_card.suit) == card:
            highest_card = card

    return highest_card    

def move(player: Player, leading_suit, trump_suit):
    #argument validity check
    if not isinstance(player, Player):
        return "Invalid player"
    if (leading_suit not in red_suits+black_suits) or (trump_suit not in red_suits+black_suits):
        return "Invalid suits"
    if len(player.hand) == 0:
        return "Player is out of cards - this should not happen"

    #randomly pick the first valid card, can achieve by shuffling and selecting the first valid card
    player.hand.shuffle()

    #first iterate to find a 'valid' card - leading suit (must play if you have one)
    for card in player.hand.cards:
        if card.suit == leading_suit or card.suit == trump_suit:
            card_to_return = card
            player.hand.cards.remove(card) #create a pop and remove method maybe?
            return card_to_return

    #else just pop last card = as good as any random choice since the hand is shuffled 
    return player.hand.cards.pop() #create a pop and remove method maybe?

def greedy_move(player, leading_card, trump_card):
    #argument validity check
    if not isinstance(player, Player):
        return "Invalid player"
    if (not isinstance(leading_card, Card)) or (not isinstance(trump_card, Card)):
        return "Invalid leading or trump card"
    if len(player.hand) == 0:
        return "Player is out of cards - this should not happen"

    low_trump_cards, high_trump_cards, leading_suit_cards, remaining_cards = [], [], [], []

    for card in player.hand.cards:
        #if the trump and leading card suit are the same, all matching
        #cards will go into high trump or low trump
        if card.suit == trump_card.suit or str(card) == "A of Hearts":
            ## high are only 5, J and A
            if (card.face == '5' or card.face == 'J' or str(card) == "A of Hearts") and compare_cards(leading_card, card, leading_card.suit, trump_card.suit) == card:
                high_trump_cards.append(card)
            else:
                low_trump_cards.append(card)
        elif card.suit == leading_card.suit:
            leading_suit_cards.append(card)
        else:
            remaining_cards.append(card)

    if high_trump_cards:
        play_card = highest_card(high_trump_cards, leading_card, trump_card)
    elif low_trump_cards:
        play_card = highest_card(low_trump_cards, leading_card, trump_card)
    elif leading_suit_cards:
        play_card = highest_card(leading_suit_cards, leading_card, trump_card)
    else:
        value_dict = {}
        
        for card in remaining_cards:
            value_dict.update({card:0})

        for card in remaining_cards:
            if card.suit == "Spades" or card.suit == "Clubs":
                values = {"K":13,"Q":12,"J":11,"A":10,"2":9,"3":8,"4":7,"5":6,"6":5,"7":4,"8":3,"9":2,"10":1}
            elif card.suit == "Hearts":
                values = {"A":13,"K":12,"Q":11,"J":10,"10":9,"9":8,"8":7,"7":6,"6":5,"5":4,"4":3,"3":2,"2":1}
            else:
                values = {"K":13,"Q":12,"J":11,"10":10,"9":9,"8":8,"7":7,"6":6,"5":5,"4":4,"3":3,"2":2,"A":1}

            value_dict[card] = values[card.face]
        play_card = min(value_dict, key=value_dict.get)
 
    player.hand.cards.remove(play_card)
    return play_card

def random_move(player, leading_card, trump_card):
    #argument validity check
    if not isinstance(player, Player):
        return "Invalid player"
    if (not isinstance(leading_card, Card)) or (not isinstance(trump_card, Card)):
        return "Invalid leading or trump card"
    if len(player.hand) == 0:
        return "Player is out of cards - this should not happen"

    player_has_trump = False
    player_has_leading = False

    low_trump_cards = []
    high_trump_cards = []
    leading_suit_cards = []
    remaining_cards = []

    for card in player.hand.cards:
        #if the trump and leading card suit are the same, all matching
        #cards will go into high trump or low trump
        if card.suit == trump_card.suit or str(card) == "A of Hearts":
            ## high are only 5, J and A
            if (card.face == '5' or card.face == 'J' or str(card) == "A of Hearts") and compare_cards(leading_card, card, leading_card.suit, trump_card.suit) == card:
                high_trump_cards.append(card)
            else:
                low_trump_cards.append(card)
        elif card.suit == leading_card.suit:
            leading_suit_cards.append(card)
        else:
            remaining_cards.append(card)

    if leading_card.suit == trump_card.suit or str(leading_card) == "A of Hearts":
        if low_trump_cards: 
            play_card_index = random.randint(0, len(high_trump_cards+low_trump_cards)-1) #if player has a low trump card, they have to play a trump card
            play_card = (high_trump_cards+low_trump_cards)[play_card_index]
        else:
            play_card_index = random.randint(0, len(high_trump_cards+leading_suit_cards+remaining_cards)-1) #can play high trump, leading_cards, remaining cards
            play_card = (high_trump_cards+leading_suit_cards+remaining_cards)[play_card_index]
    else:
        if leading_suit_cards:
            play_card_index = random.randint(0, len(leading_suit_cards + high_trump_cards + low_trump_cards)-1) #play at random from leading_suit_cards, high_trump_cards or low_trump_cards
            play_card = (leading_suit_cards + high_trump_cards + low_trump_cards)[play_card_index]
        else:
            play_card_index = random.randint(0, len(high_trump_cards+low_trump_cards+remaining_cards)-1) #play at random from high_trump, low_trump or remaining cards
            play_card = (remaining_cards + high_trump_cards + low_trump_cards)[play_card_index]

    player.hand.cards.remove(play_card)
    return play_card

def worst_move(player, leading_card, trump_card):
    #argument validity check
    if not isinstance(player, Player):
        return "Invalid player"
    if (not isinstance(leading_card, Card)) or (not isinstance(trump_card, Card)):
        return "Invalid leading or trump card"
    if len(player.hand) == 0:
        return "Player is out of cards - this should not happen"


    low_trump_cards = []
    high_trump_cards = []
    leading_suit_cards = []
    remaining_cards = []

    for card in player.hand.cards:
        #if the trump and leading card suit are the same, all matching
        #cards will go into high trump or low trump
        if card.suit == trump_card.suit or str(card) == "A of Hearts":
            ## high are only 5, J and A
            if (card.face == '5' or card.face == 'J' or str(card) == "A of Hearts") and compare_cards(leading_card, card, leading_card.suit, trump_card.suit) == card:
                high_trump_cards.append(card)
            else:
                low_trump_cards.append(card)
        elif card.suit == leading_card.suit:
            leading_suit_cards.append(card)
        else:
            remaining_cards.append(card)

    if leading_card.suit == trump_card.suit or str(leading_card) == "A of Hearts":
        if low_trump_cards: 
            lowest_card_values = {} #have to play a trump card - play lowest trump
            for card in low_trump_cards: #only check low because we wnat to play lowest
                lowest_card_values.update({card: 0})
            for card in low_trump_cards:
                if card.face == "5":
                    lowest_card_values[card] = 14
                elif card.face == "J":
                    lowest_card_values[card] = 13
                elif str(card) == "A of Hearts":
                    lowest_card_values[card] = 12
                elif card.face == "A":
                    lowest_card_values[card] = 11
                else:
                    if card.colour == "Black":
                        trump_black_values = {"K":10, "Q":9, "2":8,"3":7,"4":6,"6":5,"7":4,"8":3,"9":2,"10":1}
                        lowest_card_values[card] = trump_black_values[card.face]
                    else:
                        trump_red_values = {"K":10, "Q":9,"2":1,"3":2,"4":3,"6":4,"7":5,"8":6,"9":7,"10":8}
                        lowest_card_values[card] = trump_red_values[card.face]

            play_card = min(lowest_card_values, key=lowest_card_values.get)
        else:
            if remaining_cards:
                remaining_cards_values = {} #play lowest from remaining cards
                for card in remaining_cards:
                    remaining_cards_values.update({card: 0})
                for card in remaining_cards:
                    if card.colour == "Black":
                        non_trump_black_values = {"K":13, "Q":12, "J":11, "A":10, "2":9, "3":8, "4":7, "5":6, "6":5, "7":4, "8":3, "9":2, "10":1}
                        remaining_cards_values[card] = non_trump_black_values[card.face]
                    else:
                        non_trump_red_values = {"K":13, "Q":12, "J":11, "10":10, "9":9, "8":8, "7":7, "6":6, "5":5, "4":4, "3":3, "2":2, "A":1}
                        remaining_cards_values[card] = non_trump_red_values[card.face]
                play_card = min(remaining_cards_values, key=remaining_cards_values.get)
            else:
                #if lower trumps, play from that, else play from higher
                if low_trump_cards:
                    lowest_card_values = {} #have to play a trump card - play lowest trump
                    for card in low_trump_cards: #only check low because we wnat to play lowest
                        lowest_card_values.update({card: 0})
                    for card in low_trump_cards:
                        if card.face == "5":
                            lowest_card_values[card] = 14
                        elif card.face == "J":
                            lowest_card_values[card] = 13
                        elif str(card) == "A of Hearts":
                            lowest_card_values[card] = 12
                        elif card.face == "A":
                            lowest_card_values[card] = 11
                        else:
                            if card.colour == "Black":
                                trump_black_values = {"K":10, "Q":9, "2":8,"3":7,"4":6,"6":5,"7":4,"8":3,"9":2,"10":1}
                                lowest_card_values[card] = trump_black_values[card.face]
                            else:
                                trump_red_values = {"K":10, "Q":9,"2":1,"3":2,"4":3,"6":4,"7":5,"8":6,"9":7,"10":8}
                                lowest_card_values[card] = trump_red_values[card.face]

                    play_card = min(lowest_card_values, key=lowest_card_values.get)
                else:
                    high_trump_cards_values = {}
                    for card in high_trump_cards:
                        high_trump_cards_values.update({card: 0})
                    for card in high_trump_cards:
                        if card.face == "5":
                            high_trump_cards_values[card] = 13
                        elif card.face == "J":
                            high_trump_cards_values[card] = 12
                        elif str(card) == "A of Hearts":
                            high_trump_cards_values[card] = 11
                        else:
                            high_trump_cards_values[card] = 10
                    play_card = min(high_trump_cards, key=high_trump_cards_values.get)
            
    else:
        if leading_suit_cards:
            leading_suit_cards_values = {} #play lowest leading suit card
            for card in leading_suit_cards:
                leading_suit_cards_values.update({card: 0})
            for card in leading_suit_cards:
                if card.colour == "Black":
                    non_trump_black_values = {"K":13, "Q":12, "J":11, "A":10, "2":9, "3":8, "4":7, "5":6, "6":5, "7":4, "8":3, "9":2, "10":1}
                    leading_suit_cards_values[card] = non_trump_black_values[card.face]
                else:
                    non_trump_red_values = {"K":13, "Q":12, "J":11, "10":10, "9":9, "8":8, "7":7, "6":6, "5":5, "4":4, "3":3, "2":2, "A":1}
                    leading_suit_cards_values[card] = non_trump_red_values[card.face]
            play_card = min(leading_suit_cards_values, key=leading_suit_cards_values.get)

        else:
            if remaining_cards:
                remaining_cards_values = {} #play lowest from remaining cards
                for card in remaining_cards:
                    remaining_cards_values.update({card: 0})
                for card in remaining_cards:
                    if card.colour == "Black":
                        non_trump_black_values = {"K":13, "Q":12, "J":11, "A":10, "2":9, "3":8, "4":7, "5":6, "6":5, "7":4, "8":3, "9":2, "10":1}
                        remaining_cards_values[card] = non_trump_black_values[card.face]
                    else:
                        non_trump_red_values = {"K":13, "Q":12, "J":11, "10":10, "9":9, "8":8, "7":7, "6":6, "5":5, "4":4, "3":3, "2":2, "A":1}
                        remaining_cards_values[card] = non_trump_red_values[card.face]
                play_card = min(remaining_cards_values, key=remaining_cards_values.get)
            elif low_trump_cards:
                lowest_card_values = {} #have to play a trump card - play lowest trump
                for card in low_trump_cards: #only check low because we wnat to play lowest
                    lowest_card_values.update({card: 0})
                for card in low_trump_cards:
                    if card.face == "5":
                        lowest_card_values[card] = 14
                    elif card.face == "J":
                        lowest_card_values[card] = 13
                    elif str(card) == "A of Hearts":
                        lowest_card_values[card] = 12
                    elif card.face == "A":
                        lowest_card_values[card] = 11
                    else:
                        if card.colour == "Black":
                            trump_black_values = {"K":10, "Q":9, "2":8,"3":7,"4":6,"6":5,"7":4,"8":3,"9":2,"10":1}
                            lowest_card_values[card] = trump_black_values[card.face]
                        else:
                            trump_red_values = {"K":10, "Q":9,"2":1,"3":2,"4":3,"6":4,"7":5,"8":6,"9":7,"10":8}
                            lowest_card_values[card] = trump_red_values[card.face]

                play_card = min(lowest_card_values, key=lowest_card_values.get)
            
            else:
                #play lowest from high trumps
                high_trump_cards_values = {}
                for card in high_trump_cards:
                    high_trump_cards_values.update({card: 0})
                for card in high_trump_cards:
                    if card.face == "5":
                        high_trump_cards_values[card] = 13
                    elif card.face == "J":
                        high_trump_cards_values[card] = 12
                    elif str(card) == "A of Hearts":
                        high_trump_cards_values[card] = 11
                    else:
                        high_trump_cards_values[card] = 10
                play_card = min(high_trump_cards, key=high_trump_cards_values.get) 

    player.hand.cards.remove(play_card)
    return play_card




deck1 = Deck()
deck1.shuffle()
player1 = Player("Arch")
for x in range(5):
    player1.add_to_hand(deck1.deal_card())


l_card = Card("Spades", "A")
t_card = Card("Clubs", "5")
print("Trump is", t_card)
print("Leading card is", l_card)
print("Player has cards")
for card in player1.hand.cards:
    print(card)
test_play = worst_move(player1, l_card, t_card)
print("Player plays:")
print(test_play)





        
    


