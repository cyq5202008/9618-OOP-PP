#a
class Animal:
    def __init__(self,Name,Sound,Size,Intelligence):
        self.Name = Name #str
        self.Sound = Sound #str
        self.Size = Size #int
        self.Intelligence = Intelligence #int
    def Description(self):
        return(f"The animal's name is {self.Name} , it makes a {self.Sound} , its size is {self.Size} and its intelligence level is {self.Intelligence}")
#b
class Parrot(Animal):
    def __init__(self, Name, Sound, Size, Intelligence, WingSpan, NumberWords):
        Animal.__init__(self,Name,Sound,Size,Intelligence)
        self.WingSpan = WingSpan #int
        self.NumberWords = NumberWords #int
    def ChangeNumberWords(self, AddNumberWords):
        self.NumberWords += AddNumberWords
    def Description(self):
        return(f"The animal's name is {self.Name} , it makes a {self.Sound} , its size is {self.Size} and its intelligence level is {self.Intelligence}. It has a wingspan of {self.WingSpan} cm and can say {self.NumberWords} words.")
#c
class Wolf(Animal):
    def __init__(self, Name, Sound, Size, Intelligence, TerritorySize):
        Animal.__init__(self,Name,Sound,Size,Intelligence)
        self.TerritorySize = TerritorySize #int
    def SetTerritorySize(self,AddTerritorySize):
        self.TerritorySize += AddTerritorySize
    def Description(self):
        return(f"The animal's name is {self.Name} , it makes a {self.Sound} , its size is {self.Size} and its intelligence level is {self.Intelligence}. Its territory is {self.TerritorySize} square miles.")

def Main():
    P1 = Parrot("Chewie","Squawk",1,10,30,29)
    W1 = Wolf("Nighteyes","Howl",8,7,100)
    A1 = Animal("Copper","Neigh",10,6)
    
    W1.SetTerritorySize(-20)
    P1.ChangeNumberWords(2)
    
    print(A1.Description())
    print(P1.Description())
    print(W1.Description())

Main()