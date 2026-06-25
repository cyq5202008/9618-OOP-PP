#a
class Picture():
    def __init__(self,pDesc,pWidth,pHeight,pFrameColour):
        self.__Desc = pDesc
        self.__Width = pWidth
        self.__Height = pHeight
        self.__FrameColour = pFrameColour
        
    #b
    def GetDescription(self):
        return self.__Desc
    def GetWidth(self):
        return self.__Width
    def GetHeight(self):
        return self.__Height
    def GetColour(self):
        return self.__FrameColour
    #c
    def SetDescription(self, newDesc):
        self.__Desc = newDesc

#d
Pictures = [] #declare 100 element in array 

#e
def ReadData():
    try:
        file = open("C:/Users/IT12/.vscode/JC2/Flowers.txt",'r')
        line = file.readline().strip()
        while line != "":
            Desc = line
            Width = int(file.readline().strip())
            Height = int(file.readline().strip())
            FrameColour = file.readline().strip()
            Pictures.append(Picture(Desc,Width,Height,FrameColour))
            line = file.readline().strip()
        return len(Pictures)
    except FileNotFoundError as e:
        print(f"File not found!{e}")

#f
ReadData() #Read data from file

#g

def __main__():
    usercolourframe = input("Enter a frame colour to search for: ")
    usermaxwidth = int(input("Enter a maximum width: "))
    usermaxheight = int(input("Enter a maximum height: "))
    for i in range (len(Pictures)):
        if usercolourframe.lower() == Pictures[i].GetColour().lower():
            if Pictures[i].GetWidth() <= usermaxwidth :
                if Pictures[i].GetHeight() <= usermaxheight:
                    print(Pictures[i].GetDescription(), Pictures[i].GetWidth(),Pictures[i].GetHeight(),Pictures[i].GetColour())
__main__()
