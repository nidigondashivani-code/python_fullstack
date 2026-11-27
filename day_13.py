# class Bank:
#    def __init__(self):
#      self.__balance=5000
#    def __show(self):
#        print(self.__balance)
# class details(Bank):
#     b=Bank()
#     b._Bank__show()
# d=details()


#protected
# class Bank:
#    def __init__(self):
#      self.__balance=5000
#    def _show(self):
#        print(self.__balance)
# class details(Bank):
#     b=Bank()
#     b._show()
# d=details()


#customer name (public)
#Account number (protected)
#Account Balance (Private)


# class BankAccount:
#     def __init__(self,name,account_no,balance):
#         #public
#         self.c_name =name
#         #protected
#         self._acc_no=account_no
#         #private
#         self.__balance=balance
#     #public method
#     def display_customer(self):
#         print("Customer Name:", self.c_name)
#     #protected method
#     def _display_account(self):
#         print("Account Number:",self._acc_no)
#     #private method
#     def __check_balance(self):
#         print("Current Balance:",self.__balance)

#     def deposite(self,amount):
#         self.__balance+=amount
#         print("Deposited:",amount)
#     def withdraw(self,amount):
#         if amount <=self.__balance: 
#             self.__balance-=amount
#             print("withdraw is successfull")    
#         else:
#             print("Insufficient Balance") 

# ba= BankAccount("Ram",3456789,35000)
# ba.display_customer()
# ba._display_account()
# ba._BankAccount__check_balance()
# ba.deposite(1000)
# ba.withdraw(500)
# ba._BankAccount__check_balance()

class Animal:
    def sound(self):
        print("Animals make sound")

class Dog(Animal):
    
    def bark(self):
        print("Dog Barks")

d = Dog()

d.sound()
d.bark()

#parent class lo bank : bank_name ,branch,bank_details()
#child class lo customer: customer_name and account_number ,customer_details()

#output
#bank name:
#branch name:
#custmoer name
#account_number:
