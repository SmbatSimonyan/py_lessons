# def asteroid_collision(asteroids):
#     list = []

#     for a in asteroids:
#         while list and a < 0 < list[-1]:
#             if list[-1] < -a:
#                 list.pop()         
#                 continue
#             elif list[-1] == -a:
#                 list.pop()          
#             break
#         else:
#             list.append(a)

#     return list
#____________________________________________________________
# def parts_sums(ls):
#     total = sum(ls)
#     ls1 = [total]

#     for x in ls:
#         total -= x
#         ls1.append(total)

#     return ls1
#_________________________________________________________________
# def total(arr):
#     total = 0

#     for i in range(2, len(arr)):
#         t = True
#         for j in range(2, int(i**0.5) + 1):
#             if i % j == 0:
#                 t = False
#                 break

#         if t:
#             total += arr[i]

#     return total
#_________________________________________________________--
# def count_smileys(arr):
#     count = 0

#     for s in arr:
#         if len(s) == 2:
#             if (s[0] in ":;") and (s[1] in ")D"):
#                 count += 1

#         elif len(s) == 3:
#             if (s[0] in ":;") and (s[1] in "-~") and (s[2] in ")D"):
#                 count += 1

#     return count
#______________________________________________________________________________
# def find_outlier(integers):
#     countodd = 0
#     counteven = 0

#     for i in integers:
#         if i % 2 == 0:
#             counteven += 1
#         else:
#             countodd += 1

#     if counteven > countodd:
#         for i in integers:
#             if i % 2 != 0:
#                 return i
#     else:
#         for i in integers:
#             if i % 2 == 0:
#                 return i
#_______________________________________________
# def duplicate_count(text):
#     text1 =text.lower()
#     list = []
#     for i in text1:
#         if i not in list and text1.count(i)>1:
#             list.append(i)
            
#     return len(list)
#_________________________________________________________
# def to_camel_case(text):
#     words = text.replace("-", "_").split("_")
    
#     result = words[0]
    
#     for w in words[1:]:
#         result += w[0].upper() + w[1:]
        
#     return result
#__________________________________________________________
# def pig_it(text):
#     result = []

#     for word in text.split():
#         if word.isalpha():
#             result.append(word[1:] + word[0] + "ay")
#         else:
#             result.append(word)

#     return " ".join(result)
            