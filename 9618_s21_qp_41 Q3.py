#a
class TreasureChest:
    def __init__(self,question,answer,points):
        self.__question = question #str
        self.__answer = answer #int
        self.__points = points #int

    #c
    def getQuestion(self):
        return self.__question
    def checkAnswer(self, UserAnswer):
        if UserAnswer == self.__answer :
            return True
        else:
            return False
    def getPoints(self, Attempts):
        if  Attempts == 1:
            return int(self.__points)
        elif Attempts == 2:
            return int(self.__points/2)
        elif Attempts == 3 or Attempts == 4:
            return int(self.__points//3)
        else :
            return 0

#b
ArrayTreasure = []
def ReadData():
    global ArrayTreasure
    try:
        file = open("C:/Users/IT12/.vscode/JC2/TreasureChestData.txt","r")
        line = file.readline().strip()
        while line != "":
            Question = line
            Answer = int(file.readline().strip())
            Points = int(file.readline().strip())
            ArrayTreasure.append(TreasureChest(Question ,Answer, Points))
            line = file.readline().strip()

    except FileNotFoundError as e :
        print(f"File not found!{e}")

ReadData()

#civ
def __main__ ():
    UserQuestionChoice = int(input("Please pick from 1 to 5: "))

    for i in range (5):
        if i == UserQuestionChoice - 1 :
            print(ArrayTreasure[i].getQuestion())
            UserAnswer = int(input ("Enter Your Answer: "))
            Count = 1
            while ArrayTreasure[i].checkAnswer(UserAnswer) == False: 
                print("Incorrect! Try Again!")
                UserAnswer = int(input ("Enter Your Answer: "))
                Count += 1
            print("Correct!")
            print(f"{ArrayTreasure[i].getPoints(Count)} points awarded!")

__main__()

