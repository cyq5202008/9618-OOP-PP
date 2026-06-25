#ai
class Device():
    def __init__(self,pDevice_Name, pBrand, pBattery_Life, pPrice):
        self.__Device_Name = pDevice_Name
        self.__Brand =pBrand
        self.__Battery_Life = pBattery_Life
        self.__Price = pPrice
    def Get_Device_Name(self):
        return self.__Device_Name
    def Get_Brand(self):
        return self.__Brand
    def Get_Battery_Life(self):
        return self.__Battery_Life
    def Get_Price(self):
        return self.__Price
    def Print_Details(self):
        print(self.Get_Device_Name(), self.Get_Brand(), self.Get_Battery_Life(), self.Get_Price())

#aii
class Phone(Device):
    def __init__(self,pDevice_Name, pBrand, pBattery_Life, pPrice, pStorage):
        super().__init__(pDevice_Name, pBrand, pBattery_Life, pPrice)
        self.__Storage = pStorage
    def Get_Storage(self):
        return self.__Storage
    def Print_Details(self):
        print(self.Get_Device_Name(), self.Get_Brand(), self.Get_Battery_Life(), self.Get_Price(), self.Get_Storage())

#aiii
class Laptop(Device):
    def __init__(self,pDevice_Name, pBrand, pBattery_Life, pPrice, pRam):
        super().__init__(pDevice_Name, pBrand, pBattery_Life, pPrice)
        self.__Ram = pRam
    def Get_Ram(self):
        return self.__Ram
    def Print_Details(self):
        print(self.Get_Device_Name(), self.Get_Brand(), self.Get_Battery_Life(), self.Get_Price(), self.Get_Ram())


class Tablet(Device):
    def __init__(self,pDevice_Name, pBrand, pBattery_Life, pPrice, pScreen_Size):
        super().__init__(pDevice_Name, pBrand, pBattery_Life, pPrice)
        self.__Screen_Size = pScreen_Size
    def Get_Screen_Size(self):
        return self.__Screen_Size
    def Print_Details(self):
        print(self.Get_Device_Name(), self.Get_Brand(), self.Get_Battery_Life(), self.Get_Price(), self.Get_Screen_Size())

#b
def ReadDeviceData():
    DeviceArray = []
    try:
        file = open("Devices.txt", 'r')
        line =file.readline().strip()
        while line != "":
            List = line.split(",")
            if List[0] == "Phone":
                DeviceArray.append(Phone(List[1], List[2], List[3], List[4], List[5]))
            elif List[0] == "Laptop":
                DeviceArray.append(Laptop(List[1], List[2], List[3], List[4], List[5]))
            elif List[0] == "Tablet":
                DeviceArray.append(Tablet(List[1], List[2], List[3], List[4], List[5]))
            line = file.readline().strip()
        file.close()
        return DeviceArray

    except IOError as e:
        print("File Not Found" , e)
        return []
    

#c
def PrintDevices(DeviceArray):
    for device in DeviceArray:
        device.Print_Details()

#di
Devices = ReadDeviceData()
PrintDevices(Devices)

#dii
# FlashX 2000 TechNova 18 299.99 128
# MobileOne Pro AlphaCom 24 249.99 64
# Vega Z3 QuantumTech 20 349.99 256
# UltraNova S CoreX 22 399.99 512
# SonicPro 5 PixelWorks 16 199.99 32
# Luxora 8 VisionTech 14 149.99 16
# EdgeBook 15 TechNova 10 799.99 16
# VisionBook 13 PixelWorks 12 549.99 8
# CoreMate 17 QuantumTech 8 1199.99 32
# StreamBook X14 TechNova 15 699.99 12
# ProTech 16 SmartVision 7 1299.99 64
# DataPad 13 NextGen 10 899.99 16
# TabX Ultra HyperNova 15 499.99 10.5
# Slate 7 Pro QuantumTech 18 299.99 8
# VisionPad 10 TechNova 12 399.99 12
# SuperTab 12 PixelWorks 14 399.99 10

#ei
def ChooseDevice(DeviceArray):
    ResultArray = []
    Budget = int(input("Enter your budget: "))
    Brand = input("Enter preferred brand: ")
    MinBattery = int(input("Enter minimum battery life: "))
    for device in DeviceArray:
        if float(device.Get_Price()) <= Budget and device.Get_Brand() == Brand and int(device.Get_Battery_Life()) >= MinBattery:
            ResultArray.append(device)
    return ResultArray

FilteredDevices = ChooseDevice(Devices)
if len(FilteredDevices) > 0:
    PrintDevices(FilteredDevices)
else:
    print("No devices meet the requirements.")

#eii
# Enter your budget: 500
# Enter preferred brand: TechNova
# Enter minimum battery life: 10
# FlashX 2000 TechNova 18 299.99 128
# VisionPad 10 TechNova 12 399.99 12