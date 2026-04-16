#1
# list = [1,"aram",3,"Karen",56,"Artur"]
#2
# list = ["HP", "Asus","Dell","Mac","Lenovo"]
# for i in list:
#     if i == "Mac":
#         print(True)
#3
# password = input("enter the password: ")
# chars = ["!","@","#","$","%","&","*"]
# if len(password)>8:
#     numcount=0
#     charscount = 0
#     for i in password:
#         if i.isdigit():
#             numcount+=1
#         if i in chars:
#             charscount+=1
#     if numcount >= 2 and charscount >=2:
#         print("strong")
#     else:
#         print("enter new password")
# else:
#     print("enter new password")
#4
# link = input("enter the link: ")
# if "v=" in link:
#     start = link.index("v=")+2
#     id_ = link[start:]
# else:
#     print("no id")
# print(id_)
#5
# word = input("enter the word: ")
# word = word.upper()
# if word == word[::-1]:
#     print(True)
# else:
#     print(False)
#6
# string = input("enter the word: ")
# string = list(string)
# print(string)
#7
# num = input("enter the numbers: ")
# mylist = []
# for i in num:
#     if i.isdigit():
#         number = int(i)
#         if number % 2 == 0:
#             mylist.append(number)
# print(mylist)
#8
# mylist = [1,14,7,9,8,7]
# for i in mylist:
#     if i % 2 == 0:
#         mylist.remove(i)
# print(mylist)
#10
# mylist = [1,2,3,4,9,4,3,2,1]
# newlist = list(set(mylist))
# print(newlist)