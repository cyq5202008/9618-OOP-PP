class Character():
    def __init__(self,pName,pXPosition,pYPosition):
        self.__Name = pName
        self.__XPosition = pXPosition
        self.__YPosition = pYPosition
    def GetXPosition(self):
        return self.__XPosition
    def GetYPosition(self):
        return self.__YPosition
    def SetXPosition(self,Value):
        if Value > 10000:
            Value = 10000
        elif Value < 0:
            Value = 0
        self.__XPosition = Value
    def SetYPosition(self,Value):
        if Value > 10000:
            Value = 10000
        elif Value < 0:
            Value = 0
        self.__YPosition = Value
    def Move(self,String):
        if String == "up":
            self.SetYPosition(self.GetYPosition() + 10)
        elif String == "down":
            self.SetYPosition(self.GetYPosition() - 10)
        elif String == "left":
            self.SetXPosition(self.GetXPosition() - 10)
        elif String == "right":
            self.SetXPosition(self.GetXPosition() + 10)

Character1 = Character("Jack", 50, 50)    

class BikeCharacter(Character):
    def __init__(self,pName,pXPosition,pYPosition):
        super().__init__(pName,pXPosition,pYPosition)
    def Move(self,String):
        if String == "up":
            self.SetYPosition(self.GetYPosition() + 20)
        elif String == "down":
            self.SetYPosition(self.GetYPosition() - 20)
        elif String == "left":
            self.SetXPosition(self.GetXPosition() - 20)
        elif String == "right":
            self.SetXPosition(self.GetXPosition() + 20)

BikeCharacter1 = BikeCharacter("Karla", 100, 50)

Pick = ""
while Pick != "jack" and Pick != "karla":
    Pick = input("Which Character do you want to move: ")

Direction = ""
while Direction != "up" and Direction != "down" and Direction != "right" and Direction != "left":
    Direction = input("Enter the direction you want your character to move: ")

if Pick == "jack":
    Character1.Move(Direction)
    print("Jack's new position is X =", Character1.GetXPosition(), "Y =", Character1.GetYPosition())
else:
    BikeCharacter1.Move(Direction)
    print("Karla's new position is X =", BikeCharacter1.GetXPosition(), "Y =", BikeCharacter1.GetYPosition())
