import random
from Card import Card
from Card import faces
from Card import red_suits
from Card import black_suits
from PileOfCards import PileOfCards
from Deck import Deck
from Player import Player

import yaml
import matplotlib.pyplot as plt

card_value = {"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J":11, "Q":12, "K":13, "A":14}

def show_results(title, players, score_board, rounds, draws=0, plot=True):
    print(f"\n{title}: {rounds} rounds")
    for p in players:
        wins = score_board[p.name]
        print(f"  {p.name} ({p.tactic}): {wins} wins ({wins / rounds * 100:.1f}%)")
    if draws:
        print(f"  Draws: {draws} ({draws / rounds * 100:.1f}%)")
    if not plot:
        return
    labels = [f"{p.name}\n({p.tactic})" for p in players]
    rates = [score_board[p.name] / rounds * 100 for p in players]
    bars = plt.bar(labels, rates)
    plt.bar_label(bars, fmt="%.1f%%")
    plt.xlabel("Player (strategy)")
    plt.ylabel("Win rate (%)")
    plt.title(f"{title}: wins over {rounds} rounds")
    plt.ylim(0, max(max(rates) * 1.15, 1))
    plt.show()

def play_war(config_path = "war_config.yaml"):
    with open(config_path) as f:
        config = yaml.safe_load(f)

    player_names = [player["name"] for player in config["players"]]
    rounds = config["rounds"]
    score_board = {name: 0 for name in player_names}

    for game in range(rounds):
        winner = play_game(player_names)
        score_board[winner] += 1

    for name in player_names:
        print(f"{name}: {score_board[name]} wins ({score_board[name] / rounds * 100:.1f}%)")
    
    return score_board

def winning_card(card_1, card_2):
    if card_value[card_1.face]>card_value[card_2.face]:
        return card_1
    return card_2

def play_game(player_names):
    #set up deck
    war_deck = Deck()
    war_deck.shuffle()

    #two players
    player1 = Player(name = player_names[0])
    player2 = Player(name = player_names[1])

    while war_deck:
        player1.add_to_hand(war_deck.deal_card())
        player2.add_to_hand(war_deck.deal_card())

    #when both players have cards, game keeps going on
    while (len(player1.hand) > 0) and (len(player2.hand) > 0):

        card_played_p1 = [player1.play_from_hand()]
        card_played_p2 = [player2.play_from_hand()]

        #while last card played have the same face, we remain at war (check for empty hand)
        while card_played_p1[-1].face == card_played_p2[-1].face:
            if (len(player1.hand) < 2):
                while not player1.hand_empty():
                    player2.add_to_bottom_of_hand(player1.play_from_hand()) #player 2 wins
                card_played_p1, card_played_p2 = [], []
                break
            if (len(player2.hand) < 2):
                while not player2.hand_empty():
                    player1.add_to_bottom_of_hand(player2.play_from_hand()) #player 1 wins
                card_played_p1, card_played_p2 = [], []
                break
            
            for x in range(2):
                card_played_p1.append(player1.play_from_hand())
                card_played_p2.append(player2.play_from_hand())
        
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

    return winner


