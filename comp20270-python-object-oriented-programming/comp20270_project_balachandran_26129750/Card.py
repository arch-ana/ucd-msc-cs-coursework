red_suits = ["Hearts", "Diamonds"]
black_suits = ["Clubs", "Spades"]
faces = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

class Card:
    def __init__(self, suit, face):

        self.suit = suit
        self.face = face

        if suit in red_suits:
            self.colour = "Red"
        else:
            self.colour = "Black"

    @property
    def suit(self):
        return self._suit
        
    @suit.setter
    def suit(self, value):
        if value in red_suits+black_suits:
            self._suit = value
        else:
            raise ValueError("Invalid suit")
    
    @property
    def face(self):
        return self._face

    @face.setter
    def face(self, value):
        if value in faces:
            self._face = value
        else:
            raise ValueError("Invalid face")

    def __str__(self):
        return f"{self.face} of {self.suit}"
