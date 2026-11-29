import random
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
player2 = Player("Suri")
player3 = Player("Anju")
player4 = Player("Ammu")
curr_players = [player1, player2, player3, player4]
score_board = {player1.name: 0, player2.name: 0, player3.name: 0, player4.name: 0}

#only decided once in the game - starting player -dealer is irrelavant for a simulation i think
# curr_player_index = random.randint(0, len(curr_players)-1)
# curr_player = curr_players[curr_player_index]
# winning_player_index = curr_player_index

#########################################################################################################

# game_winner = Player("Test")
# max_score = max(player1.score, player2.score, player3.score, player4.score)

# while max_score <25:
    # deck1 = Deck()
    # deck1.shuffle()

    # #deal cards to each player
    # set_up_round(curr_players, deck1)

    # #card after dealing to players is the trump card
    # trump_card = deck1.deal_card()

    # #within each round, there are 5 turns for each player - they have 5 cards to play
    # for turn in range(5):
        
    #     # first player establishes leading suit, we found this player outside the game because they are randomly set only once. 
    #     leading_card = curr_player.hand.deal_card()

    #     #we assume this is the winning card, until a player's card beats it
    #     winning_card = leading_card
    #     winning_player = curr_player

    #     for remaining_players in range(len(curr_players)-1):
    #         curr_player_index += 1
    #         curr_player = curr_players[(curr_player_index)%4]
            
    #         #each subsequent player plays a valid move
    #         curr_card = move(curr_player, leading_card.suit, trump_card.suit)

    #         #this card is compared against the existing winner card, if it changes to the current card, the winning card and winning player is reset
    #         if compare_cards(winning_card, curr_card, leading_card.suit, trump_card.suit) == curr_card:
    #             winning_player_index = curr_player_index #this player should set the next leading suit, so we need their index
    #             winning_player = curr_player
    #             winning_card = curr_card

    #     #when all players have played, holder of winning card gets +5 points, they play the next leading card
    #     winning_player.score += 5
    #     curr_player = curr_players[(winning_player_index)%4] ##WHAT AM I DOING HERE
    #     curr_player_index = winning_player_index
        
    #     # we don't need to wait till the hand of 5 cards are played through to end the game, if at any point someone scores 25, break
    #     if winning_player.score >= 25:
    #         break
        

    # for player in curr_players:
    #     if player.score > game_winner.score:
    #         game_winner = player
    
    # scores = [player.score for player in curr_players]
    # max_score = max(scores)

# print("Game winner is", game_winner.name)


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
    max_score = max(player1.score, player2.score, player3.score, player4.score)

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
                curr_player = curr_players[(curr_player_index)%4]
                
                #each subsequent player plays a valid move
                curr_card = move(curr_player, leading_card.suit, trump_card.suit)

                #this card is compared against the existing winner card, if it changes to the current card, the winning card and winning player is reset
                if compare_cards(winning_card, curr_card, leading_card.suit, trump_card.suit) == curr_card:
                    winning_player_index = curr_player_index #this player should set the next leading suit, so we need their index
                    winning_player = curr_player
                    winning_card = curr_card

            #when all players have played, holder of winning card gets +5 points, they play the next leading card
            winning_player.score += 5
            curr_player = curr_players[(winning_player_index)%4] ##WHAT AM I DOING HERE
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

