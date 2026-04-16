#1
# celsus = float(input("enter the celsus: "))
# fahrenheit = (celsus *9/5) + 32
# print(fahrenheit)

#2
# fahrenheit = float(input("enter the celsus: "))
# celsus = (fahrenheit - 32) / 1.8
# print(celsus)

#3
# minute = float(input("enter minute: "))
# seconds = minute * 60
# print(seconds)

#4
# day = int(input("enter the count of day: "))
# minute = day *24 *60
# seconds = day * 24 * 3600
# print(minute,seconds,type(minute),type(seconds))

#5
# angle1 = float(input("Enter angle1: "))
# angle2 = float(input("Enter angle2: "))
# if angle1 < 90 and angle2 < 90:
#     angle3 = 180 - (angle1 + angle2)
#     if angle3 == 90:
#         print("The triangle has a 90 degree angle.")
#     else:
#         print("The triangle does NOT have a 90 degree angle.")
# else:
#     print("angle1 and angle2 must be less than 90 degrees.")

#6
# angle1 = float(input("Enter first angle: "))
# angle2 = float(input("Enter second angle: "))
# third_angle = 180 - (angle1 + angle2)
# print(third_angle)

#7
# number = int(input("enter the number: "))
# if number > 100:
#     print("true")
# else:
#     print("false")

#8
# number = float(input("Enter a number: "))
# if number % 400 == 0:
#     print("true")
# else:
#     print("false")

#9
# radius = float(input("Enter the radius: "))
# wheel_size = 2 * 3.14 * radius
# distance = 5 * wheel_size
# print(distance)

#-----------------------------------------------------homework-------------------------------------------------#
#1
# a = int(input("enter the number: "))
# b = int(input("enter the second number: "))
# print(max(a,b))


#2
# a = int(input("enter the number: "))
# b = int(input("enter the 2 number: "))
# c = int(input("enter the 3 number: "))
# print(max(a,b,c))
# print(min(a,b,c))

#3
# number = input("Enter a number: ")
# number1 = number[::-1]
# print(number1)

#4
# age = int(input("Enter age: "))
# sex = input("Enter sex (M/F): ")
# marital_status = input("Enter marital status (Y/N): ").upper()

# if age < 20 or age > 60:
#     print("ERROR")
# elif sex == 'F':
#     print("She will work only in urban areas.")
# elif sex == 'M':
#     if 20 <= age <= 40:
#         print("He may work anywhere.")
#     elif 40 < age <= 60:
#         print("He will work only in urban areas.")
# else:
#     print("ERROR")

#5
# import random

# choices = ["rock", "paper", "scissors"]

# player = input("Enter rock, paper, or scissors: ")
# computer = random.choice(choices)

# print("Computer chose:", computer)

# if player == computer:
#     print("It's a tie!")
# elif player == "rock" and computer == "scissors":
#     print("You win!")
# elif player == "paper" and computer == "rock":
#     print("You win!")
# elif player == "scissors" and computer == "paper":
#     print("You win!")
# else:
#     print("Computer wins!")


#6
# import random
# you = int(input("Enter your followers: "))
# pc = random.randint(100, 10000)
# print("PC followers:", pc)
# if you > pc * 1.2:
#     print("You are the blogger!")
# else:
#     print("PC is the blogger!")

#7
# pctime = 3
# kilometr = 12
# myspeed = 12/((3+3*10/100)/60)
# print(myspeed)
