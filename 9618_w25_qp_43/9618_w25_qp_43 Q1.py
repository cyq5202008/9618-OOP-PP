class BoardObject():
    def __init__(self,pCode,pValue):
        self.__Code = pCode
        self.__Value = pValue
    def GetCode(self):
        return self.__Code
    def GetValue(self):
        return self.__Value

Object1 = BoardObject("A", 2)
Object2 = BoardObject("B", 3)
Object3 = BoardObject("C", 5)
Object4 = BoardObject("D", 2)
Object5 = BoardObject("E", 7)

class Board():
    def __init__(self):
        self.__TheBoard = [[BoardObject("-", 0) for _ in range(10)] for _ in range(10)]
    def GetObject(self, Row, Column):
        return self.__TheBoard[Row][Column]
    def SetObject(self, pBoardObject, Row, Column):
        self.__TheBoard[Row][Column] = pBoardObject
    def DisplayBoard(self): 
        for x in range(10): 
            OutputLine = "" 
            for y in range(10): 
                OutputLine = OutputLine + str(self.__TheBoard[x][y].GetCode()) + " " 
            print(OutputLine) 

Board1  = Board()
Board1.SetObject(Object1, 0, 0) 
Board1.SetObject(Object2, 9, 9) 
Board1.SetObject(Object3, 4, 5) 
Board1.SetObject(Object4, 2, 2) 
Board1.SetObject(Object5, 8, 7) 
Board1.DisplayBoard()

Flag = False
while Flag == False:
    ValueRow = int(input("Enter the Row: "))
    if ValueRow <= 9 and ValueRow >= 0:
        Flag = True

Flag = False
while Flag == False:
    ValueColumn = int(input("Enter the Coloumn: "))
    if ValueColumn <= 9 and ValueColumn >= 0:
        Flag = True


GuessObject = Board1.GetObject(ValueRow, ValueColumn) 
if GuessObject.GetCode() == "-": 
    print("Miss") 
else: 
    print("You found " + str(GuessObject.GetCode()) + " with a value of " +  str(GuessObject.GetValue())) 