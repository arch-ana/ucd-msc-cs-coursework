faces = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
red_suits = ["Hearts", "Diamonds"]
black_suits = ["Clubs", "Spades"]

class Card:
    def __init__(self, suit, face):
        self._suit = suit
        self._face = face
        if self._suit in red_suits:
            self.colour = "Red"
        else:
            self.colour = "Black"

    @property
    def suit(self):
        return self._suit

    @suit.setter
    def suit(self, value):
        if value in red_suits or value in black_suits: 
            self._suit = value

    @property
    def face(self):
        return self._face

    @face.setter
    def face(self, value):
        if value in faces: 
            self._face = value

    def __str__(self):
        return f"{self.face} of {self.suit}"
