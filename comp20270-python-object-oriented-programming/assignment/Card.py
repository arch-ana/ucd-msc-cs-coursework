faces = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
red_suits = ["Hearts", "Diamonds"]
black_suits = ["Clubs", "Spades"]

class Card:
    def __init__(self, suit, face):
        if suit in red_suits+black_suits:
            self.suit = suit
        else:
            raise ValueError
        
        if face in faces:
            self.face = face
        else:
            raise ValueError

        if suit in red_suits:
            self.colour = "Red"
        else:
            self.colour = "Black"

    def __str__(self):
        return f"{self.face} of {self.suit}"
