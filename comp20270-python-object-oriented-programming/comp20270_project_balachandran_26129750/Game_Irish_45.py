import random
import yaml
from Card import Card
from Card import faces
from Card import red_suits
from Card import black_suits
from PileOfCards import PileOfCards
from Deck import Deck
from Player import Player

# function to clear player hands and distribute 5 cards 
def set_up_round(players, deck):
    for player in players: #maybe later change to 3+2
        player.hand.clear_pile() 
        for x in range(5):
            player.add_to_hand(deck.deal_card())

#function to make players play valid moves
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

    #first iterate to find a 'valid' card - leading suit or trump
    for card in player.hand.cards:
        if card.suit == leading_suit or card.suit == trump_suit:
            card_to_return = card
            player.hand.cards.remove(card) #create a pop and remove method maybe?
            return card_to_return

    #else just pop last card = as good as any random choice since the hand is shuffled 
    return player.hand.cards.pop() #create a pop and remove method maybe?

#returns the lowest trump card among a list containing only trump cards
def lowest_trump_card(trump_card_list): 
    black_trump = { "10": 1, "9": 2, "8": 3, "7": 4, "6": 5, "4": 6, "3": 7, "2": 8, "Q": 9, "K": 10, "A": 11, "J": 13, "5": 14 }
    red_trump = { "2": 1, "3": 2, "4": 3, "6": 4, "7": 5, "8": 6, "9": 7, "10": 8, "Q": 9, "K": 10, "A": 11, "J": 13, "5": 14 }

    value_mapping = {}

    for card in trump_card_list:
        if str(card) == "A of Hearts":
            value_mapping[card] = 12
        elif card.colour == "Red":
            value_mapping[card] = red_trump[card.face]
        else:
            value_mapping[card] = black_trump[card.face]
    
    return min(value_mapping, key=value_mapping.get)

#returns the lowest among a list of non-trump cards       
def lowest_non_trump_card(non_trump_card_list): 
    value_mapping = {}
    
    for card in non_trump_card_list:
        value_mapping.update({card: 0})
    
    for card in non_trump_card_list:
        if card.colour == "Black":
            black_non_trump = {"10": 1, "9": 2, "8": 3, "7": 4, "6": 5, "5": 6, "4": 7, "3": 8, "2": 9, "A": 10, "J": 11, "Q": 12, "K": 13}
            value_mapping[card] = black_non_trump[card.face]
        else:
            red_non_trump = { "A": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "J": 11, "Q": 12, "K": 13 } #although A is mentioned here, it won't affect min because the list passed will not contain trump cards and A hearts is trump
            value_mapping[card] = red_non_trump[card.face]

    return min(value_mapping, key=value_mapping.get)

# function for a random valid move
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

# function for a greedy valid move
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

# function for a generous valid move
def generous_move(player, leading_card, trump_card):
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
            play_card = lowest_trump_card(low_trump_cards)
        else:
            if remaining_cards:
                play_card = lowest_non_trump_card(remaining_cards)
            elif leading_suit_cards:
                play_card = lowest_non_trump_card(leading_suit_cards)
            else:
                play_card = lowest_trump_card(high_trump_cards)
    else:
        if leading_suit_cards:
            play_card = lowest_non_trump_card(leading_suit_cards)
        else:
            if remaining_cards:
                play_card = lowest_non_trump_card(remaining_cards)
            elif low_trump_cards:
                play_card = lowest_trump_card(low_trump_cards)
            else:
                play_card = lowest_trump_card(high_trump_cards) #play at random from high_trump, low_trump or remaining cards (lowest remaining, lowest low trump, lowest high trump)

    player.hand.cards.remove(play_card)
    return play_card

# function to find the highest card in a list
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

# function to compare the winning card between two cards
def compare_cards(first_card: Card, second_card: Card, leading_suit, trump_suit):
    
    #checking validity of arguments
    if (not isinstance(first_card, Card)) or (not isinstance(second_card, Card)):
        return "At least one of the objects being compared are not a Card"
    if (trump_suit not in (red_suits+black_suits)) or (leading_suit not in (red_suits+black_suits)):
        return "Invalid suit"
    
    #comparison logic
    if first_card.suit != second_card.suit:
        if second_card.suit == trump_suit:
            if str(first_card) == "A of Hearts":
                if second_card.face == "5" or second_card.face == "J":
                    return second_card
                else:
                    return first_card
            else:
                return second_card
        elif str(second_card) == "A of Hearts":
            if first_card.suit == trump_suit:
                if first_card.face == "5" or first_card.face == "J":
                    return first_card
                else:
                    return second_card
            else:
                return second_card
        else:
            return first_card
    else:
        if first_card.suit == trump_suit:
            if first_card.colour == "Red":
                value = {"5":13,"J":12,"A":11,"K":10,"Q":9,"10":8,"9":7,"8":6,"7":5,"6":4,"4":3,"3":2,"2":1}
            else:
                value = {"5":13,"J":12,"A":11,"K":10,"Q":9,"2":8,"3":7,"4":6,"6":5,"7":4,"8":3,"9":2,"10":1}
        else:
            if first_card.suit == "Hearts":
                value = {"A":13,"K":12,"Q":11,"J":10,"10":9,"9":8,"8":7,"7":6,"6":5,"5":4,"4":3,"3":2,"2":1}
            elif first_card.suit == "Diamonds":
                value = {"K":13,"Q":12,"J":11,"10":10,"9":9,"8":8,"7":7,"6":6,"5":5,"4":4,"3":3,"2":2,"A":1}
            else:
                value = {"K":13,"Q":12,"J":11,"A":10,"2":9,"3":8,"4":7,"5":6,"6":5,"7":4,"8":3,"9":2,"10":1}

    if value[first_card.face] > value[second_card.face]:
        return first_card
    else:
        return second_card

#########################################################################################################

#4 players initialized with names
player1 = Player("Gokul")
player2 = Player("Suri", "Greedy")
player3 = Player("Anju", "Generous")

curr_players = [player1, player2, player3]

# 1000-game scoreboard
score_board = {}
for player in curr_players:
    score_board.update({player.name:0})

#########################################################################################################

def play_irish45():
    for games in range(1000):

        #for each game, clear player scores
        for player in curr_players:
            player.score = 0

        #for each GAME, select the random first player
        curr_player_index = random.randint(0, len(curr_players)-1)
        curr_player = curr_players[curr_player_index]
        winning_player_index = curr_player_index

        #for each game, set up a dummy winner player and max_score to run the while loop
        game_winner = Player("Test")
        max_score = max(player.score for player in curr_players)

        while max_score <25:
            deck1 = Deck()
            deck1.shuffle()

            #deal cards to each player
            set_up_round(curr_players, deck1)

            #card after dealing to players is the trump card
            trump_card = deck1.deal_card()

            #within each round, there are 5 turns for each player - they have 5 cards to play
            for turn in range(5):
                
                # first player establishes leading suit, we found this player outside the game because they are randomly set only once. 
                leading_card = curr_player.hand.deal_card()

                #we assume this is the winning card, until a player's card beats it
                winning_card = leading_card
                winning_player = curr_player

                for remaining_players in range(len(curr_players)-1):
                    curr_player_index += 1
                    curr_player = curr_players[(curr_player_index)%(len(curr_players))]
                    
                    #each subsequent player plays a valid move
                    if curr_player.tactic == "Random":
                        curr_card = random_move(curr_player, leading_card, trump_card)
                    if curr_player.tactic == "Greedy":
                        curr_card = greedy_move(curr_player, leading_card, trump_card)
                    if curr_player.tactic == "Generous":
                        curr_card = generous_move(curr_player, leading_card, trump_card)

                    #this card is compared against the existing winner card, if it changes to the current card, the winning card and winning player is reset
                    if compare_cards(winning_card, curr_card, leading_card.suit, trump_card.suit) == curr_card:
                        winning_player_index = curr_player_index #this player should set the next leading suit, so we need their index
                        winning_player = curr_player
                        winning_card = curr_card

                #when all players have played, holder of winning card gets +5 points, they play the next leading card
                winning_player.score += 5
                curr_player = curr_players[(winning_player_index)%(len(curr_players))] ##WHAT AM I DOING HERE
                curr_player_index = winning_player_index
                
                # we don't need to wait till the hand of 5 cards are played through to end the game, if at any point someone scores 25, break
                if winning_player.score >= 25:
                    break
                

            for player in curr_players:
                if player.score > game_winner.score:
                    game_winner = player
            
            scores = [player.score for player in curr_players]
            max_score = max(scores)

        score_board[game_winner.name] += 1

    print(score_board)

# for games in range(1000):

    #for each game, clear player scores
    for player in curr_players:
        player.score = 0

    #for each GAME, select the random first player
    curr_player_index = random.randint(0, len(curr_players)-1)
    curr_player = curr_players[curr_player_index]
    winning_player_index = curr_player_index

    #for each game, set up a dummy winner player and max_score to run the while loop
    game_winner = Player("Test")
    max_score = max(player.score for player in curr_players)

    while max_score <25:
        deck1 = Deck()
        deck1.shuffle()

        #deal cards to each player
        set_up_round(curr_players, deck1)

        #card after dealing to players is the trump card
        trump_card = deck1.deal_card()

        #within each round, there are 5 turns for each player - they have 5 cards to play
        for turn in range(5):
            
            # first player establishes leading suit, we found this player outside the game because they are randomly set only once. 
            leading_card = curr_player.hand.deal_card()

            #we assume this is the winning card, until a player's card beats it
            winning_card = leading_card
            winning_player = curr_player

            for remaining_players in range(len(curr_players)-1):
                curr_player_index += 1
                curr_player = curr_players[(curr_player_index)%(len(curr_players))]
                
                #each subsequent player plays a valid move
                if curr_player.tactic == "Random":
                    curr_card = random_move(curr_player, leading_card, trump_card)
                if curr_player.tactic == "Greedy":
                    curr_card = greedy_move(curr_player, leading_card, trump_card)
                if curr_player.tactic == "Generous":
                    curr_card = generous_move(curr_player, leading_card, trump_card)

                #this card is compared against the existing winner card, if it changes to the current card, the winning card and winning player is reset
                if compare_cards(winning_card, curr_card, leading_card.suit, trump_card.suit) == curr_card:
                    winning_player_index = curr_player_index #this player should set the next leading suit, so we need their index
                    winning_player = curr_player
                    winning_card = curr_card

            #when all players have played, holder of winning card gets +5 points, they play the next leading card
            winning_player.score += 5
            curr_player = curr_players[(winning_player_index)%(len(curr_players))] ##WHAT AM I DOING HERE
            curr_player_index = winning_player_index
            
            # we don't need to wait till the hand of 5 cards are played through to end the game, if at any point someone scores 25, break
            if winning_player.score >= 25:
                break
            

        for player in curr_players:
            if player.score > game_winner.score:
                game_winner = player
        
        scores = [player.score for player in curr_players]
        max_score = max(scores)

    score_board[game_winner.name] += 1

# print(score_board)

play_irish45()
