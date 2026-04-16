#1
# k = 1 
# n = int(input("enter the number: "))
# while k != n+1:
#     print(k ** 3, end = " ")
#     k+= 1
#__________________________
#2
# name = input("enter the name: ")
# partq = int(input("enter the partq: "))
# while partq !=0:
#     print(f"{name} dzer partqy kazmum e {partq}")
#     k = int(input("vorqann eq uzum marel: "))
#     partq -= k
#________________________________
#3
# k= int(input("enter the number: "))
# lenght = 0
# for i in str(k):
#     lenght +=1
# print(lenght)
#_________________________________
#4
# drakan = 0
# bacasakan = 0
# while True:
#     k = int(input("enter the number: "))
#     if k>0:
#         drakan+=1
#     elif k<0:
#         bacasakan+=1
#     else:
#         break
# print("darakan= ", drakan)
# print("bacasakan = ", bacasakan)
#_________________________________________
#5
# n = 1
# k=0
# while n != 8:
#     print(n,"hours")
#     xndir = int(input("how many exercises has done maksim:  "))
#     zang = int(input("your wife is calling 1-answer 0- no: "))
#     if zang == 1:
#         k+=1
#     n+=1
# if k > 0:
#     print("you need to go supermarket!")
#_____________________________________________________________
#6
# x = int(input("enter your money: "))
# p = int(input("enter the procent: "))
# y = int(input("enter the finish money: "))
# year = 0
# while x < y:
#     x+= x*p//100
#     year +=1
# print(year)
#_____________________________________________________________
#7
# import random
# b = random.randint(1,10)
# while True:
#     a=int(input("guess the number: "))
#     if a == b:
#         print("you win!!!")
#         break
#     if a < b:
#         print("your number is lower")
#     else:
#         print("your number is higher")
#__________________________________________________
#8
# low = 1
# high = 100

# for step in range(7):
#     guess = (low + high) // 2
#     print("the number is:", guess,"?")

#     answer = input("higher (2), lower (3), or equal (1)? ")

#     if answer == "1":
#         print("pc win!!!!")
#         break
#     elif answer == "2":
#         low = guess + 1
#     elif answer == "3":
#         high = guess - 1
#____________________________________________________________
#9
# s = 0
# for i in range(10):
#     number = int(input("enter the numbers: "))
#     if number > 0 and number % 2 == 0 :
#         s += 1
# print(s)
#_______________________________________________________
#10
# sallary = int(input("enter your sallary: "))
# totalsallary = 0
# result = 0
# for i in range(12):
#     totalsallary += sallary
# result = totalsallary/12
# print("your sallary's mog is",result)
#______________________________________________________
#11
# n = int(input("enter the number: "))
# k=1
# for i in range(1,n+1):
#     k*=i
# print(k)
#___________________________________________________
#12
# num_students = int(input("enter the stdents count: "))

# count_5 = 0
# count_4 = 0
# count_3 = 0

# for i in range(1, num_students + 1):
#     grade = int(input(f"enter {i} students grade(3,4 or 5): "))
#     if grade == 5:
#         count_5 += 1
#     elif grade == 4:
#         count_4 += 1
#     elif grade == 3:
#         count_3 += 1

# if count_5 > count_4 and count_5 > count_3:
#     print("Today, there are more excellent students")
# elif count_4 > count_5 and count_4 > count_3:
#     print("Today, there are more good students")
# elif count_3 > count_5 and count_3 > count_4:
#     print("Today, there are more average students")
#__________________________________________________________________
#13
# a = int(input("enter a: "))
# b = int(input("enter b: "))

# total = 0
# count = 0

# for number in range(a, b + 1):
#     if number % 3 == 0:
#         total += number
#         count += 1

# if count > 0:
#     average = total / count
#     print(f"the mog is {average}")
# else:
#     print("there are not any number that devided to 3")
#_____________________________________________________________________
#14
# tiv = input("enter the number: ")
# if int(tiv[0]) * int(tiv[1]) * 3 == int(tiv):
#     print("yes")
# else:
#     print("no") 
#_________________________________________________________________
#15
# total_cards = int(input("enter the count of cards: "))
# expected_sum = total_cards * (total_cards + 1) // 2
# remaining_sum = 0
# for i in range(1, total_cards):
#     card_number = int(input(f"enter {i} cards number: "))
#     remaining_sum += card_number
# missing_card = expected_sum - remaining_sum

# print(f"missing card number: {missing_card}")