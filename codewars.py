# def likes(names):
#     if len(names) == 0:
#         return "no one likes this"
#     elif len(names) == 1:
#         return f"{names[0]} likes this"
#     elif len(names) == 2:
#         return f"{names[0]} and {names[1]} like this"
#     elif len(names) == 3:
#         return f"{names[0]}, {names[1]} and {names[2]} like this"
#     else:
#         return f"{names[0]}, {names[1]} and {len(names) - 2} others like this"
#_______________________________________________________________________________________
# def even_or_odd(number):
#     if number % 2 == 0:
#         return 'Even'
#     else:
#         return 'Odd'
# print(even_or_odd(9))
#________________________________________________________________________________________
# def move_zeros(lst):
#     count = lst.count(0)    
#     for i in range(count):
#         lst.remove(0)
#         lst.append(0)
#     return lst
#__________________________________________________________________________________________
# create_phone_number(numbers):
#     numbers
#     return f"({numbers[0]}{numbers[1]}{numbers[2]}) {numbers[3]}{numbers[4]}{numbers[5]}-{numbers[6]}{numbers[7]}{numbers[8]}{numbers[9]}"
#_________________________________________________________________________________________________
# def sum_strings(x, y):
#     return str(int(x)+int(y))
#________________________________________________________________________________
# def pig_it(text):
#     result = []
#     for i in text.split():  
#         if i.isalpha():    
#             result.append(i[1:] + i[0] + 'ay')
#         else:              
#             result.append(i)
#     return ' '.join(result)
#_____________________________________________________________________________________
# def digital_root(n):
#     while n >= 10:
#         summ = 0
#         for i in str(n): 
#             summ += int(i)
#         n = summ
#     return n