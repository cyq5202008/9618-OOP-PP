#ai
class Horse():
    def __init__ (self,pName,pMaxFenceHeight,pPercentageSuccess):
        self.__Name = pName #String
        self.__MaxFenceHeight =pMaxFenceHeight #Integer
        self.__PercentageSuccess = pPercentageSuccess #Integer
    #aii
    def GetName(self):
        return self.__Name
    def GetMaxFenceHeight(self):
        return self.__MaxFenceHeight
    
    #d
    def Success(self,Height,Risk):
        if self.__MaxFenceHeight < Height:
            return self.__PercentageSuccess * 0.2
        else:
            if Risk == 1:
                return self.__PercentageSuccess
            elif Risk == 2: 
                return self.__PercentageSuccess * 0.9 
            elif Risk == 3: 
                return self.__PercentageSuccess * 0.8 
            elif Risk == 4: 
                return self.__PercentageSuccess * 0.7 
            else: 
                return self.__PercentageSuccess * 0.6 
    

#bi   
Horses = [] #Declare Array with two spaces Horse Object
Horses.append(Horse("Beauty",150,72))
Horses.append(Horse("Jet",160,65))
for i in range(2):
    print(Horses[i].GetName())

class Fence():
    def __init__(self,pHeight,pRisk):
        self.__Height = pHeight #int
        self.__Risk = pRisk #int
    def GetHeight(self):
        return self.__Height
    def GetRisk(self):
        return self.__Risk

#c
Course = [] #Declare Array Course
for i in range (4):
    HeightFence = int(input("Enter the Height for Fence: "))
    RiskFence = int(input("Enter the Risk for Fence: "))
    while HeightFence < 70 or HeightFence > 180:
        HeightFence = int(input("Enter the Height for Fence between 70 and 180 inculsive", i))
    while RiskFence < 1 or RiskFence > 5:
        RiskFence = int(input("Enter the Risk for Fence between 1 and 5 inculsive", i))
    Course.append(Fence(HeightFence, RiskFence))

#e
AverageSuccess = []
for i in range(2):
    Total = 0
    for x in range(4):
        ChanceOfSuccess = Horses[i].Success(Course[x].GetHeight(), Course[x].GetRisk())
        print(Horses[i].GetName(), "Fence", x+1 , "chance of sucess is", ChanceOfSuccess, "%" )
        Total += ChanceOfSuccess
    Average = Total/4
    AverageSuccess.append(Average)
    print (Horses[i].GetName(),"average succes rate is", AverageSuccess[i])

Highest = 0 
Winner = -1 
for x in range(2): 
    if Highest < AverageSuccess[x]: 
        Winner = x 
        Highest = AverageSuccess[x] 
print(Horses[Winner].GetName(), " has the highest chance of success ")