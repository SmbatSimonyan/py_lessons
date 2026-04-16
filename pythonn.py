#1
# s = 0
# for i in range(10):
#     number = int(input("enter the numbers: "))
#     if number > 0 and number % 2 == 0 :
#         s += 1
# print(s)



#2
# sallary = int(input("enter your sallary: "))
# totalsallary = 0
# result = 0
# for i in range(12):
#     totalsallary += sallary
# result = totalsallary/12
# print("your sallary's mog is",result)


#4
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




#5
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



#6
# tiv = input("enter the number: ")
# if int(tiv[0]) * int(tiv[1]) * 3 == int(tiv):
#     print("yes")
# else:
#     print("no") 


# 7
# total_cards = int(input("enter the count of cards: "))
# expected_sum = total_cards * (total_cards + 1) // 2
# remaining_sum = 0
# for i in range(1, total_cards):
#     card_number = int(input(f"enter {i} cards number: "))
#     remaining_sum += card_number
# missing_card = expected_sum - remaining_sum

# print(f"missing card number: {missing_card}")


#1
# grechka = 100
# amskan = 4
# for i in range (1,grechka//amskan + 1):
#     mnacacgrechka = grechka - i*amskan
#     print(mnacacgrechka)



#6
# folder_size = 12
# paper_size = int(input("enter the paper size: "))
# calel = 0
# while paper_size > folder_size:
#     paper_size /= 2
#     calel += 1
# print("texavorelu hamar petqe cales ",calel," angam")
