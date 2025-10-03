# def calculateGmean(a,b):
#     mean = (a*b)/(a+b)
#     print(mean)

# def isGreater(a,b):
#     if(a>b):
#         print("a is greater")
#     else:
#         print("b is greater")

# num = int(input())
# for i in range(num):
#     a = int(input("enter a : "))
#     b = int(input("enter b : "))
#     calculateGmean(a,b)
#     isGreater(a,b)


#arguements
def name(**name):
    print(type(name))
    print("Hello,", name["fname"],name["mname"], name["lname"])

name(mname = "singh", lname = "rajput", fname = "roushan")
print("and")
name(mname = "", lname = "ranjan", fname = "akash")