# #to get the  keys from the dictnory
# student = {
#     "shiva": 100,
#     "ravi": 90,
#     "ram": 85
# }

# try:
#     n = input("Enter name of the student: ")
#     for key in student:
#         if n ==key:
#             print("Name:", key)

# except:
#     print("Student does not exist")
# print(10/0)
# import sys ,os
# try:
#     print(10/0)
# except NameError:
#      print()
# except :
#     print("Error occurred")

# try:

#     num = int(input("Enter Number: "))

#     print(100/num)

# except ZeroDivisionError:
#     print("Cannot divide by zero")
# except TypeError:
#     print("Enter int type")
# except:
#     print("Please enter valid integer")

# try:
#     num = int(input("Enter Number: "))
#     print(100/num)
   
# except:
#     print("Some Error")
# else:
#     print("Program Executed Successfully") 

# try:
#     marks=int(input("Enter your marks:"))
#     print(marks)
# except:
#     print("Enter your marks in int format")
# else:
#     print("Here is your marks!")
# try:
#     list=["banana","apple","mango","Grapes"]
#     index=int(input("Enter a index number:"))
#     print("Your fruit!",list[index])
# except IndexError:
#     print("Invalid Index")
# except ValueError:
#     print("Enter the value in numeric format")
# except:
#     print("Error Occured")
# else:
#     print("thank you!")

#ATM amount withdraw
# balance=5000
# try:
#     amount=int(input("Enter your withdrawal amount:"))

#     if  amount > balance:
#         print("Inssufficent Balance")
#     else:
#         balance-=amount
# except ValueError:
#     print("Enter in numeric format")
# except:
#     print("Error occured!")
# else:
#     print("Transaction Successfull")
#     print("Remaining Balance:",balance)
# finally:
#     print("=======Uniou Bank============")

#Online food ordering

# menu={
#     "pizza":150,
#     "Burger":120,
#     "sanwitch":70
# }
# try:
#     item=
#     quantity=
#     total=menu[item] * quantity
# except KeyError:
#     print("foor item not avaliable")
# except ValueError:
#     print("")
# except Exception:
#     print("")
# else:
#     print("==============Bill============")
#     print("Food item:",item)
#     print("Quantity:",quantity)
#     print("Total Bill",total)
#     print("===========Thank You============")




# balance=5000
# try:
#     amount=int(input("Enter your withdrawal amount:"))

#     if  amount > balance:
#         raise Exception("Insufficent Balance")
   
#     balance-=amount
#     print("Transaction Successfull")
#     print("Remaining Balance:",balance)
# except Exception as e:
#     print(e)
# finally:
#     print("=======Union Bank============")


# #voting system
# try:
#     age=int(input("Enter age:"))
#     if age <18:
#         raise Exception("You are not eligible to vote")
#     print("You can vote")
# except Exception as e:
#     print(e)

balance=10
try:
    deposit=int(input("Enter deposite amount:"))
    if deposit<=0:
        raise Exception("Deposit amount must be > zero")
    balance+=deposit
    print("Amount deposited successfully",balance)
except Exception as e:
    print(e)


