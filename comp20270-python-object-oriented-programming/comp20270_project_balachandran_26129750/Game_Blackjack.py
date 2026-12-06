import random
from Card import Card
from PileOfCards import PileOfCards
from Deck import Deck
from Player import Player

import yaml
import matplotlib.pyplot as plt

card_values = {"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9,"10":10,"J":10,"Q":10,"K":10,"A":11}

# returns the value of a single card
def get_card_value(card):
    return card_values[card.face]

# for a player, this function returns the number of aces in their hand
def aces_in_player_hand(player):
    aces = 0
    for card in player.hand.cards:
        if card.face == "A":
            aces += 1
    return aces

# for a player, this function returns the value of their hand
def value_of_player_hand(player):
    hand_value = 0
    num_aces = aces_in_player_hand(player)

    for card in player.hand.cards:
        hand_value += card_values[card.face]

    while hand_value > 21 and num_aces>0:
        hand_value -= 10
        num_aces -= 1

    return hand_value

# hit - function that allows player to take another card and prints the card they have added
def hit(player, card):
    player.add_to_hand(card)
    return f"{player.name} hits {str(card)}"

# stand - function announces player standing and prints their final cards
# def stand(player):
#     print(f"{player.name} stands with following cards")
#     print(player.hand) 

# function allocates chips to a player if they win
def winning_a_bet(player): #win bet
    player.chips += 2*player.bet_amount

# function allocates chips to a player if they draw
def drawing_a_bet(player):
    player.chips += player.bet_amount

# function for player and dealer to agree on a random bet in the multiple of 5 
def bet(player, dealer):
    max_bet = min(player.chips, dealer.chips)
    while max_bet%5 != 0:
        max_bet -= 1
    max_multiple = max_bet//5 #AI suggested integer conversion
    if max_multiple == 0:
        max
    bet_amount = (random.randint(1,max_multiple))*5
    # print("Bet amount is", bet_amount, "\n")
    player.bet(bet_amount)
    dealer.bet(bet_amount)

# function for players to randomly decides to hit or stand
def player_action(player, deck):
    while True:
        if value_of_player_hand(player) > 21: #guess i can combine these
            break
        elif value_of_player_hand(player) == 21:
            break
        
        player_choices = ["Hit", "Stand"]
        action = player_choices[random.randint(0,1)]

        if action == "Hit":
            # print("Player hits")
            card = deck.deal_card()
            # print("Card is", str(card))
            hit(player, card)
            # print("Hand is now worth", value_of_player_hand(player), "\n")
        else:
            # print("Player stands with following cards and hand value", value_of_player_hand(player), "\n")
            # print(player.hand)
            break

# function for dealers to hit/stand with the 17 rule and print their hand; its a game rule
def dealer_action(player, deck):
    while value_of_player_hand(player) < 17:
        # print("Dealer hits")
        card = deck.deal_card()
        # print("Card is", str(card))
        hit(player, card)
        # print("Hand is now worth", value_of_player_hand(player), "\n")

    # print("Dealer stands with following cards and hand value", value_of_player_hand(player))
    # print(player.hand)


def show_results(score_board, rounds, draws = 0):
    for name in score_board:
        print(f"{name}: {score_board[name]} wins ({score_board[name] / rounds * 100:.1f}%)")
    print(f"Draws: {draws} ({draws / rounds * 100:.1f}%)")

def play_blackjack(config_path = "blackjack_config.yaml", rounds = None):
    with open(config_path) as f:
        config = yaml.safe_load(f)

    starting_chips = config["chips"]
    rounds = rounds or config["rounds"]
    player = Player(name = config["players"][0]["name"], chips = starting_chips)
    dealer = Player(name = config["players"][1]["name"], chips = starting_chips)
    player_wins = 0
    dealer_wins = 0
    draws = 0

    for game in range(rounds): #3-game demo, ends early if players run out of chips

        player.chips = starting_chips 
        dealer.chips = starting_chips 

        if player.chips >=5 and dealer.chips >= 5:

            player.hand.clear_pile()
            dealer.hand.clear_pile()

            # print(f"\nBlackjack round {game+1} begins!\n")
            # print(f"Min chips to play: 5; Bet amounts in multiples of 5. \n")

            # print(f"Player {player.name} has {player.chips} chips")
            # print(f"Dealer {dealer.name} has {dealer.chips} chips")

            #initate deck
            deck = Deck()
            deck.shuffle()

            #bets are agreed
            bet(player, dealer)

            # deal two cards each
            for x in range(2):
                player.add_to_hand(deck.deal_card())
                dealer.add_to_hand(deck.deal_card())

            # show both of players cards
            # print(f"Player {player.name} has following cards with value {value_of_player_hand(player)}:")
            # print(player.hand)

            # show one of dealer's cards
            # print(f"Dealer {dealer.name} has following cards with value {get_card_value(dealer.hand.cards[0])}:")
            # print(dealer.hand.cards[0], "\n")

            # random player action between hitting and standing
            # print("Players turn:\n")
            player_action(player, deck)

            if value_of_player_hand(player) > 21:
                # print("Player busts, Dealer wins!")
                winning_a_bet(dealer)
                dealer_wins += 1 #AI caught error
            else:
                if value_of_player_hand(player) == 21:
                    # print("Player hit 21! Dealer's turn.")
                    pass
                else:
                    # print("Dealer's turn\n")
                    pass
                
                dealer_action(dealer, deck)

                #winner settlement
                if value_of_player_hand(dealer) > 21:
                    # print("Dealer busts, player wins")
                    winning_a_bet(player)
                    player_wins += 1
                elif value_of_player_hand(player) > value_of_player_hand(dealer):
                    # print("Player wins!")
                    winning_a_bet(player)
                    player_wins += 1
                elif value_of_player_hand(player) == value_of_player_hand(dealer):
                    # print("Draw!")
                    drawing_a_bet(player)
                    drawing_a_bet(dealer)
                    draws += 1
                else:
                    # print("Dealer wins")
                    winning_a_bet(dealer)
                    dealer_wins += 1
            
            # print("*****************************")
        
        else:
            
            # print("Insufficient chips, game ends :(")
            # print("*****************************")
            break

    # print("Final holdings:\n")
    # print("Player wins:", player_wins)
    # print("Dealer wins:", dealer_wins)
    # print("Draws:", draws)
    # print("Player chips:", player.chips)
    # print("Dealer chips:", dealer.chips)

    score_board = {player.name: player_wins, dealer.name: dealer_wins}
    show_results(score_board, rounds, draws)

    return score_board
