class Picture():
    def __init__(self,pDesc,pWidth,pHeight,pFrameColour):
        self.__Description = pDesc #str
        self.__Width = pWidth #int
        self.__Height = pHeight #int
        self.__FrameColour = pFrameColour #str
    def GetDescription(self):
        return self.__Description
    def GetHeight(self):
        return self.__Height
    def GetWidth(self):
        return self.__Width
    def GetColour(self):
        return self.__FrameColour
    def SetDescription(self, pDescription):
        self.__Description = pDescription


PictureArray = [] #Declare 100 elements of type picture

def ReadData():
    try:
        file = open("Pictures.txt",'r')
        line = file.readline().strip()
        Count = 0
        while line != "":
            Description = line
            Width = int(file.readline().strip())
            Height = int(file.readline().strip())
            FrameColour = file.readline().strip()
            PictureArray.append(Picture(Description, Width, Height, FrameColour))
            Count += 1
            line = file.readline().strip()
        return Count

    except IOError as e:
        print("File Not Found")


ReadData()
ColourPictureFrame = input("Enter The colour of the frame: ") 
PictureMaxWidth = int(input("Enter the picture max width: "))
PictureMaxHeight = int(input("Enter the picture max height: "))

for i in range(len(PictureArray)):
    if PictureArray[i].GetColour().lower() == ColourPictureFrame.lower() and PictureArray[i].GetWidth() <= PictureMaxWidth and PictureArray[i].GetHeight() <= PictureMaxHeight:
        print(PictureArray[i].GetDescription() , PictureArray[i].GetWidth() )
