
# for i in range(1,4):
#     print(i,"th of i iteration")
#     print("i=",i)
#     for j in range(1,4):
#         print(j,"th of j iteration")
#         print("j=",j)
#         print(i*j)
# try:
#     a=10
#     b=0
#     print(a/b)
#     print(gdgkshl)
# except:
#     print("Mislead inputs")

# matrix=[[i*j for j in range(1,4)] for i in range(1,4)]
# print(matrix)


# try:
#     a = int(input("Enter First Number: "))
#     b = int(input("Enter Second Number: "))

#     print(a/b)

# except:

#     print("Cannot divide by zero")

try:
    age = int(input("Enter Age: "))
    print(age)
except ZeroDivisionError:
    print("Give the value in int format")
except ValueError:
    print("give proper input")
try:
    print("hii",age)

except NameError:
    print("name is not there")
except:
    print("Give the value in int format")
else:
    print("Helo")


print("10" + "20")