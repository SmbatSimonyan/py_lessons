#137
# import random
# results = {}
# for i in range(2, 13):
#     results[i] = 0
# for i in range(1000):
#     zar1 = random.randint(1, 6)
#     zar2 = random.randint(1, 6)
#     total = zar1 + zar2
#     results[total] += 1
# for i in range(2, 13):
#     sim_percent = results[i] / 1000 * 100
#     print(i, "|", round(sim_percent, 2), "%")
#__________________________________________________________
#138
# dictt = {
#     ".,?!:":1,
#     "ABC":2,
#     "D E F":3,
#     "GHI":4,
#     "JKL":5,
#     "MNO":6,
#     "PQRS":7,
#     "TUV":8,
#     "WXYZ":9,
#     " ":0
# }
# text = input("enter the text: ").upper()
# for i in text:
#     for j in dictt:
#         if i in j:
#             number = str(dictt[j])
#             presses = j.index(i) + 1
#             print(number * presses, end=" ")

#__________________________________________________________________________
# roman = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
# s = input("enter the roman number: ").upper()
# total = 0
# for i in range(len(s)):
#     if i+1 < len(s) and roman[s[i]] < roman[s[i+1]]:
#         total -= roman[s[i]]
#     else:
#         total += roman[s[i]]
# print("the number is:", total)
