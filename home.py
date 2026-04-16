# slotA = [[1, 6], [15, 23], [40, 61], [88, 100]]
# slotB = [[4, 9], [10, 13], [17, 28], [32, 50], [58, 63], [77, 83], [85, 96]]
# duration = 8
# i = 0
# j = 0
# while i < len(slotA) and j < len(slotB):
#     start = max(slotA[i][0], slotB[j][0])
#     end = min(slotA[i][1], slotB[j][1])
#     if end - start >= duration:
#         print([start, start + duration])
#         break
#     if slotA[i][1] < slotB[j][1]:
#         i += 1
#     else:
#         j += 1
#__________________________________________________________________
# mylist = [5,0,3,1,4,6,7,9,8]
# mylist.sort()
# i = 0
# while True:
#     if i not in mylist:
#         print(i)
#         break
#     else:
#         i+=1