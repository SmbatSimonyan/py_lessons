#85
# from math import *
# a = int(input("enter the a: "))
# b = int(input("enter the b: "))
# def c() :
#     c = sqrt(a**2 + b**2)
#     return c
# print(c())
#___________________________________________
#88
# mylist = []
# for i in range(3):
#     a = int(input("enter the number: "))
#     mylist.append(a)
# mylist.sort()
# def m():
#     return mylist[1]
# print(m())
#________________________________________________
#94
# a = int(input("enter the a: "))
# b = int(input("enter the b: "))
# c = int(input("enter the c: "))
# def t():
#     k = True
#     if a>=b+c or c >= b+a or b >= c+a or a==0 or b ==0 or c == 0:
#         k = False
#     return k
# print(t())
#________________________________________________________________________
#98
# from math import *
# tiv = int(input("enter the number: "))
# def parz():
#     t = True
#     for i in range(2,int(sqrt(tiv))+1):
#         if tiv % i == 0:
#             t = False
#     return t
# if parz():
#     print("parz e")
# else:
#     print("parz che")
#_______________________________________________
#99
# from math import *
# tiv = int(input("enter the number: "))
# def parz():
#     t = tiv +1
#     while True:
#         p = True
#         for i in range(2,t):
#             if t %i == 0:
#                 p =False
#         if p:
#             return t
#         t = t+1
# print(parz())
#__________________________________________________
#101
# import random
# def hamar():
#     letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#     if random.randint(0, 1) == 0:
#         plate = ""
#         for i in range(3):
#             plate += random.choice(letters)
#         for i in range(3):
#             plate += str(random.randint(0, 9))
#     else:
#         plate = ""
#         for i in range(4):
#             plate += str(random.randint(0, 9))
#         for i in range(3):
#             plate += random.choice(letters)
#     return plate
# print(hamar())
#__________________________________________________________
#109
# def magic(day, month, year):
#     return day * month == year % 100
# for year in range(1900, 2000):
#     for month in range(1, 13):
#         for day in range(1, 32):
#             if magic(day, month, year):
#                 print(day, month, year)

