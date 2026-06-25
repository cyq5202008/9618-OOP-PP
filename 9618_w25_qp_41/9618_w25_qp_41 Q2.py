#a
class Train():
    def __init__(self,pTrainIDNumber,pRoute):
        self.__TrainIDNumber = pTrainIDNumber #string
        self.__Route =pRoute #integer
    def GetTrainIDNumber(self):
        return self.__TrainIDNumber
    def GetRoute(self):
        return self.__Route
    
#b
T1 = Train("12ADV", 134)
T2 = Train("33ART", 20)
T3 = Train("9FKF", 3)
T4 = Train("21VBC",24)

class Station():
    def __init__(self,pStationID,pNumberPlatforms):
        self.__StationID = pStationID #string
        self.__NumberPlatforms = pNumberPlatforms #int
        self.__Trains =[] #array of train
        self.__NumberTrains = 0 #int
    def AddTrains(self, NewTrain):
        if self.__NumberTrains >= self.__NumberPlatforms:
            return False
        else:
            self.__Trains.append(NewTrain)
            self.__NumberTrains += 1
            return True
  
    def GetTrains(self):
        if self.__NumberTrains == 0: 
            return "There are no trains" 
        print( "The trains at station " + self.__StationID + " are:" )
        for x in range(self.__NumberTrains): 
            print(self.__Trains[x].GetTrainIDNumber() + " on route number " + str(self.__Trains[x].GetRoute())) 

Station1 = Station("STH",2)
Station2 = Station("NTH",1)


if Station1.AddTrains(T1) == False:
    print("Station is full")
if Station1.AddTrains(T2) == False:
    print("Station is full")
if Station1.AddTrains(T3) == False:
    print("Station is full")
if Station2.AddTrains(T4) == False:
    print("Station is full")

Station1.GetTrains() 
Station2.GetTrains() 