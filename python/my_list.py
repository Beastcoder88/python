marks = [3,5,7,"akash",True]
# print(type(marks))
# print(marks)
# print(marks[1])
# print(marks[0])
# print(marks[2])
# print(marks[3])
# print(marks[4])

# negative indexing
# print(marks[-3]) # print(marks[len(marks)-3])

# if 7 in marks:
#     print("yes")
# else:
#     print("No")

# print(marks[0:4])
# print(marks[1:-1])
# print(marks[1:4:2]) #here 2 is a jump(after 2 jump print)
lst = [i*i for i in range(10)]
print(lst)
lst = [i*i for i in range(10) if i%2==0]
print(lst)