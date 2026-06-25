HighScores = [["","",""] for i in range (7) ]
def ReadData():
    global HighScores
    try:
        file = open("HighScoreTable.txt",'r')
        line = file.readline().strip()
        i = 0
        while line != "":

            Player = line
            GameLevel = int(file.readline().strip())
            Score = int(file.readline().strip())
            HighScores[i] = [Player,GameLevel,Score]
            i +=1
            line = file.readline().strip()

    except FileNotFoundError as e:
        print("File not Found ", e)

def OutputHighScores(parr):
    for i in range(7):
        print(parr[i][0],"reached level ", parr[i][1], "with a score of", parr[i][2])

def SortScores():
    global HighScores
    for x in range(7):
        for y in range(6):
            if HighScores[y][1] < HighScores[y+1][1]:
                HighScores[y][0] , HighScores[y+1][0] = HighScores[y+1][0] , HighScores[y][0]
                HighScores[y][1] , HighScores[y+1][1] = HighScores[y+1][1] , HighScores[y][1]
                HighScores[y][2] , HighScores[y+1][2] = HighScores[y+1][2] , HighScores[y][2]
    return HighScores


ReadData()
print("Before")
OutputHighScores(HighScores)
HighScores = SortScores()
print("After")
OutputHighScores(HighScores)
