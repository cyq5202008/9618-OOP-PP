class Horse():
    def __init__(self, pName, pMaxFenceHeight, pPercentageSuccess):
        self.__Name = pName
        self.__MaxFenceHeight = pMaxFenceHeight
        self.__PercentageSuccess = pPercentageSuccess

    def GetName(self):
        return self.__Name

    def GetMaxFenceHeight(self):
        return self.__MaxFenceHeight

    def Success(self, RiskLevel, HeightOfFence):
        if self.__MaxFenceHeight < HeightOfFence:
            return 20
        else:
            if RiskLevel == 5:
                return self.__PercentageSuccess * 0.6
            elif RiskLevel == 4:
                return self.__PercentageSuccess * 0.7
            elif RiskLevel == 3:
                return self.__PercentageSuccess * 0.8
            elif RiskLevel == 2:
                return self.__PercentageSuccess * 0.9
            elif RiskLevel == 1:
                return self.__PercentageSuccess * 1
        return 0


class Fence():
    def __init__(self, pHeight, pRisk):
        self.__Height = pHeight
        self.__Risk = pRisk

    def GetHeight(self):
        return self.__Height

    def GetRisk(self):
        return self.__Risk

Horses = []
Horses.append(Horse("Beauty", 150, 72))
Horses.append(Horse("Jet", 160, 65))

Course = []
for i in range(4):
    Height = -1
    Risk = -1
    while (Height < 0) or (Risk < 1 or Risk > 5):
        Height = int(input("Enter the Height for Course " + str(i+1) + ": "))
        Risk = int(input("Enter the Risk for Course " + str(i+1) + " (1-5): "))
    Course.append(Fence(Height, Risk))


for x in range(len(Horses)):
    for i in range(len(Course)):
        chance = Horses[x].Success(Course[i].GetRisk(), Course[i].GetHeight())
        print("The horse", Horses[x].GetName(),
              "at fence", i+1,
              "has a", chance, "% chance of success")

HighestAverage = -1
BestHorseName = ""

for x in range(len(Horses)):
    total = 0

    for i in range(len(Course)):
        chance = Horses[x].Success(Course[i].GetRisk(), Course[i].GetHeight())
        total = total + chance

    average = total / len(Course)

    print("The horse", Horses[x].GetName(),
          "has an average", average,
          "% chance of jumping over all four fences")

    if average > HighestAverage:
        HighestAverage = average
        BestHorseName = Horses[x].GetName()

print("The horse with the highest average chance of success is", BestHorseName)