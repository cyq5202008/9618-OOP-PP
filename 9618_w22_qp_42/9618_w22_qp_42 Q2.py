#a
class Character:
    def __init__(self,pName,pXCoordinate,pYCoordinate): #Initialize
        self.__Name=pName
        self.__XCoordinate=pXCoordinate
        self.__YCoordinate= pYCoordinate
    #b
    def GetName(self):
        return self.__Name
    def GetXCoordinate(self):
        return self.__XCoordinate
    def GetYCoordinate(self):
        return self.__YCoordinate
    #c
    def ChangePosition(self,XChange,YChange):
        self.__XCoordinate += XChange
        self.__YCoordinate += YChange

#d
def __main__ ():
    global CharacterArray
    CharacterArray =[]

    def ReadData():
        try:
            file= open("C:/Users/IT12/.vscode/JC2/Character.txt" ,"r")
            line= file.readline().strip()
            while line !="" :
                Name = line
                XCoordinate = int(file.readline().strip())
                YCoordinate = int(file.readline().strip())
                CharacterArray.append(Character(Name,XCoordinate,YCoordinate))
                line = file.readline().strip()

        except FileNotFoundError as e :
            print(f"File not found! {e}")
            
    Found = False
    
    ReadData()
    #e
    while not Found:
        SearchName=input("Enter Character Name:")
        for i in range (len(CharacterArray)):
            if SearchName == CharacterArray[i].GetName():
                print ("Character Found at index:", i)
                print ("Your input of Character:", SearchName, "has a position", CharacterArray[i].GetXCoordinate(), "and", CharacterArray[i].GetYCoordinate())
                Found = True
                ii=i
        if not Found:
            print ("Try Again") 
    
    #f
    MoveValid=False
    while not MoveValid:
        Move = input("Enter move (A/W/S/D): ").upper()

        if Move == "A":      # left
            CharacterArray[ii].ChangePosition(-1, 0)
            print ("Your input of Character:", SearchName, "has a Changed position", CharacterArray[ii].GetXCoordinate(), "and", CharacterArray[ii].GetYCoordinate())
            MoveValid = True
        elif Move == "D":    # right
            CharacterArray[ii].ChangePosition(1, 0)
            print ("Your input of Character:", SearchName, "has a Changed position", CharacterArray[ii].GetXCoordinate(), "and", CharacterArray[ii].GetYCoordinate())
            MoveValid = True
        elif Move == "W":    # up
            CharacterArray[ii].ChangePosition(0, 1)
            print ("Your input of Character:", SearchName, "has a Changed position", CharacterArray[ii].GetXCoordinate(), "and", CharacterArray[ii].GetYCoordinate())
            MoveValid = True
        elif Move == "S":    # down
            CharacterArray[ii].ChangePosition(0, -1)
            print ("Your input of Character:", SearchName, "has a Changed position", CharacterArray[ii].GetXCoordinate(), "and", CharacterArray[ii].GetYCoordinate())
            MoveValid = True
        else:
            print("Invalid move. Try again.")
        
__main__()    