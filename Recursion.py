#1a
def Factorial(integer):
    if integer == 0:
        return 1
    else:
        return Factorial (integer - 1 ) * integer

print(Factorial(5))

# def  Factorial(integer):
#     Total = 1
#     for i in range (1,integer+1):
#         Total *= i
#     return Total
# print(Factorial(5))

# 1b
# winding: 
# stack
# factorial (5)
#  5 * factorial (4)
#  4 * factorial (3)
#  3 * factorial (2)
#  2 * factorial (1)
#  1 * factorial (0)


# unwinding:
# factorial (0) = 1
#  1 * factorial (0) = 1*1
#  2 * factorial (1) = 2*1
#  3 * factorial (2) = 3*2
#  4 * factorial (3) = 4*6
#  5 * factorial (4) = 5*24
# factorial (5) = 120




# #2a
def SumofNaturalNumber(num):
    if num == 0:
        return 0
    else:
        return SumofNaturalNumber(num -1) + num

print(SumofNaturalNumber(4))

# def SumofNaturalNumber(num):
#     if num == 0:
#         return 0
#     else:
#         total =0 
#         for i in range (1,num+1):
#             total += i
#         return total 

# print(SumofNaturalNumber(4))



#2b
# winding:
# SumofNaturalNumber(4)
# 4+ SumofNaturalNumber(3)
# 3+ SumofNaturalNumber(2)
# 2+ SumofNaturalNumber(1)
# 1+ SumofNaturalNumber(0)

# unwinding:
# 1+ SumofNaturalNumber(0) 1+0
# 2+ SumofNaturalNumber(1) 2+1
# 3+ SumofNaturalNumber(2) 3+3
# 4+ SumofNaturalNumber(3) 4+6
# SumofNaturalNumber(4) 10

#3a
def Countdown(num):
    if num == 0 :
        print("Done")
    else:
        print(num)
        return Countdown(num -1) 
Countdown(3)

# def Countdown(num):
#     for i in range (0,num):
#         print(num - i)
#     print("Done") 
# Countdown(3)

#3b

# winding:
# Countdown(3)
# Countdown(2)
# Countdown(1)
# Countdown(0)

# unwinding:
# Countdown(0)
# Countdown(1)
# Countdown(2)
# Countdown(3)


#4
def ReverseString(str):
    if str == "":
        return ""
    else:
        return ReverseString(str[1:]) + str[0]
print(ReverseString("cat"))

# def ReverseString(str):
#     if str == "":
#         return ""
#     else:
#         flippedstring = ""
#         for i in range (len(str)):
#             flippedstring = str[0] +flippedstring
#             str = str[1:]
#         return flippedstring
# print(ReverseString("cat"))


# winding:
# ReverseString("cat")
# ReverseString("at") + "c"
# ReverseString("t") + "a" +"c"
# ReverseString("") + "t" + "a" +"c"

# unwinding:
# ReverseString("") + "tac"
# ReverseString("t") + "ac"
# ReverseString("at") + "c"
# ReverseString("cat")


#5
def baseRaisedToExponent(number1,number2):
    if number2 == 0:
        return 1
    else:
        return baseRaisedToExponent(number1, number2 -1) * number1
    
print(baseRaisedToExponent(2,3))


# def baseRaisedToExponent(number1,number2):
#     if number2 == 0:
#         return 1
#     else:
#         Total = number1
#         for i in range (1, number2):
#             Total *= number1
#     return Total
    
# print(baseRaisedToExponent(2,3))

#6
def CountDigit(num):
    if num == 0:
        return 0
    else:
        return CountDigit(num//10) + 1
    
print(CountDigit(54321))

# def CountDigit(num):
#     if num == 0:
#         return 0
#     else:
#         total = 0
#         while num > 0:
#             num = num//10
#             total +=1
#         return total
    
# print(CountDigit(54321))

#7

# def Fib(num):
#     if num == 0:
#         return 0
#     if num == 1:
#         return 1
#     else:
#         return(Fib(num -1) + Fib(num -2) )

# print(Fib(6))


#8

def SumofArray(Arr):
    if Arr == []:
        return 0
    else:
        return SumofArray(Arr[1:]) + Arr[0]
    
print(SumofArray([1,2,3,4]))


# def SumofArray(Arr):
#     if Arr == []:
#         return 0
#     else:
#         total = 0
#         for i in range(len(Arr)):
#             total += Arr[i]
#         return total
    
# print(SumofArray([1,2,3,4]))




#9

def Search (Arr, SElement, Lb , Ub):
    if Arr ==  []:
        return -1
    if Lb <= Ub:
        mid = int((Lb+Ub)/2)
        if Arr[mid] == SElement:
            return mid
        if Arr[mid] < SElement:
            return Search(Arr, SElement,  mid+1 , Ub)
        if Arr[mid] > SElement:
            return Search(Arr, SElement, Lb , mid-1)
    else:
        return -1
    
print(Search([0,1,2,3,4,5,6,7,8], 6, 0, 8))

# def Search (Arr, SElement, Lb , Ub):
#     if Arr ==  []:
#         return -1
#     else:
#         found = False
#         while Lb <= Ub and found == False:
#             mid = int((Lb+Ub)/2)
#             if Arr[mid] == SElement:
#                 return mid
#             if Arr[mid] < SElement:
#                 Lb = mid+1
#             if Arr[mid] > SElement:
#                 Ub = mid-1
#         else:
#             return -1
        
# print(Search([0,1,2,3,4,5,6,7,8], 6, 0, 8))

#10

# case 1 wehn only 1 disk just immediately put into target
# if even must put aux then target then
# if 3 must put in target first then aux then aux then target


def hanoi(n, source, auxiliary, target):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
    else:
        hanoi(n - 1, source, target, auxiliary)
        # switch the aux and target
        print(f"Move disk {n} from {source} to {target}")
        hanoi(n - 1, auxiliary, source, target)
        # switch the source and aux
hanoi(2, 'A', 'B', 'C')


# def hanoi(n, source, auxiliary, target):
#     if n == 1:
#         print(f"Move disk 1 from {source} to {target}")
#     if n//2 == 0:

#     else:
#         for i in range(n):
#             print(f"Move disk {n} from {source} to {target}")



hanoi(2, 'A', 'B', 'C')

# hanoi(2, A, B, C)
# hanoi(1, A, C, B) inside (Move disk 1 from A to B)
# Move disk 2 from A to C
# hanoi(1, B, A, C)
# Move disk 1 from B to C

# hanoi(3, A, B, C) 
#     hanoi(2, A, C, B)
#         hanoi(1, A, B, C) 
#             Move disk 1 from A to C
#         Move disk 2 from A to B
#         hanoi(1, C, A, B)
#             Move disk 1 from C to B
#     Move disk 3 from A to C
#         hanoi(2, B, A, C)
#             hanoi(1, B, C, A) 
#                Move disk 1 from B to A
#             Move disk 2 from B to C
#          hanoi(1, A, B, C)
#          Move disk 1 from A to B



