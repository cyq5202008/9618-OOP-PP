class Card():
    def __init__(self,pNumber,pColour):
        self.__Number = pNumber
        self.__Colour = pColour
    def GetNumber(self):
        return self.__Number
    def GetColour(self):
        return self.__Colour

Card1 =Card(1,"red")
Card2 =Card(2,"red")
Card3 =Card(3,"red")
Card4 =Card(4,"red")
Card5 =Card(5,"red")
Card6 =Card(1,"blue")
Card7 =Card(2,"blue")
Card8 =Card(3,"blue")
Card9 =Card(4,"blue")
Card10 =Card(5,"blue")
Card11 =Card(1,"yellow")
Card12 =Card(2,"yellow")
Card13 =Card(3,"yellow")
Card14 =Card(4,"yellow")
Card15 =Card(5,"yellow")

class Hand():
    def __init__(self,Card1,Card2,Card3,Card4,Card5):
        self.__Cards = [Card1,Card2,Card3,Card4,Card5]
        self.__FirstCard = 1
        self.__NumberCards = 5
    def GetCards(self,index):
        return self.__Cards[index]
    
Player1 = Hand(Card1,Card2,Card3,Card4,Card11)
Player2 = Hand(Card12,Card13,Card14,Card15,Card6)

def CalculateValue(PlayerHand):
    PlayerScore = 0
    for i in range(5):
        PlayerScore += PlayerHand.GetCards(i).GetNumber()
        if PlayerHand.GetCards(i).GetColour() == "red":
            PlayerScore += 5
        elif PlayerHand.GetCards(i).GetColour() == "blue":
            PlayerScore += 10
        elif PlayerHand.GetCards(i).GetColour() == "yellow":
            PlayerScore += 15
    return PlayerScore

Player1Score = CalculateValue(Player1)
Player2Score = CalculateValue(Player2)

if Player1Score > Player2Score:
    print("Player 1 has won")
elif Player1Score < Player2Score:
    print("Player 2 has won")
else:
    print("The match is a draw")