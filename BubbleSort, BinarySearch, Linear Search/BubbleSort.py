Arr = [4,6,9,2,3]
i = 0
x = 0
Upper = 5
Top = 5
Lower = 0
Swap = True
while Swap == True and Top > Lower:
    Swap = False
    for i in range (0, Top-1):
        if Arr[i] > Arr[i+1]:
            Swap = True
            Arr[i] , Arr[i+1] = Arr[i+1] , Arr[i]
    Top <- Top - 1 
print(Arr)


