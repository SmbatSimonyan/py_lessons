#44
# def sortAndDisplay(data):
#     for i in range(len(data)):
#         for j in range(len(data) - 1, 0, -1):
#             if data[j] < data[j-1]:
#                 t = data[j]
#                 data[j] = data[j-1]
#                 data[j-1] = t
#     print(data)
#______________________________________________
#45
# cutoff = int(input("Enter the cutoff number: "))
# less = []
# greater = []

# while True:
#     i = input("enter the numbers: ")
#     if i == "":
#         break
#     num = int(i)
    
#     if num < cutoff:
#         less.append(num)
#     elif num > cutoff:
#         greater.append(num)

# for x in less:
#     print(x)

# print(cutoff)

# for x in greater:
#     print(x)
#_____________________________________________
#46
# filename = input("Enter the file name: ")

# counts = {}

# with open(filename, "r") as file:
#     for i in file:
#         if i in counts:
#             counts[i] += 1
#         else:
#             counts[i] = 1

# for i in counts:
#     print(i, "-", counts[i], end="")
#______________________________________________________-
#47
# listt = [
#     [-2.0,-1.0,-0.5,-0.5],
#     [-1.0,-0.5,0.5,-0.5],
#     [-1.0,0.5,1.0,-0.5],
#     [-1.0,-0.5,-0.5,-1.0]
# ]

# s = 0
# for i in range(len(listt)):
#     for j in range(len(listt)):
#         if listt[i][j]<0:
#             s+=listt[i][j]
# print(s/13)
#____________________________________________________________
#48
# def isPalindrome(s):
#     if len(s) <= 1:
#         return True
    
#     if s[0] != s[-1]:
#         return False
    
#     return isPalindrome(s[1:-1])

# text = input("Enter a string: ")
# if isPalindrome(text):
#     print("The string is a palindrome.")
# else:
#     print("The string is not a palindrome.")
#__________________________________________________________________---
#49
# def count(ch, text):
#     count = 0
#     for i in text:
#         if i == ch:
#             count += 1
#     return count


# char = input("Enter a simvole: ")
# text = input("Enter a string: ")

# result = count(char, text)

# print("The character count is", result)
#_______________________________________________________________________---
#50
# def count(ch, text):
#     return text.count(ch)

# filename = input("Enter file name: ")

# with open(filename, "r") as f:
#     text = f.read().upper()

# total = 0
# for v in "AEIOU":
#     total += count(v, text)

# print("Total count of vowels:", total)