# for i in range(1,13):
#     print("5 X", i,"=", 5*i)
#     if(i == 10):
#         break

# print("Loop ko chhod ke nikal gya")

# for i in range(1,13):
#     print("5 X", i,"=", 5*i)
#     if(i == 10):
#         print("skip the iteration")
#         continue
i = int(input())
while True:
    print(i)
    i = i + 1
    if(i%100 == 0):
        break