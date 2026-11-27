# class Animal:
#     def sound(self):
#         print("Animal Sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog Barks")

# class cat (Dog,Animal):
#      def sound(self):
#         print("Cat meow")

# # d = Dog()
# # d.sound()
# c=cat()
# c.sound()
# c.sound()
from abc import ABC,abstractmethod
# class Vehicle(ABC):
#     @abstractmethod #decorator  # this class is called as an abstract class and also an          #unimplementation method
#     def start(self):
#         pass
# class Benz(Vehicle):
#     def start(self):
#         print("First do first gear,key twist towards right side") 
# class audi(Vehicle):
#     def start(self):
#         print("put the key,twist left side")
# b=Benz()
# b.start()
# a=audi()
# a.start()
# class ATM(ABC):
#     @abstractmethod
#     def withdraw(self,amount):
#         pass
#     @abstractmethod
#     def check_balance(self):
#         pass

# class SBIATM(ATM):

#     def __init__(self):
#         self.balance=50000
#     def withdraw(self, amount):
#         if amount <=self.balance:
#             self.balance-=amount
#             print("WITHDRAW SUCESSFULL")
#         else:
#             print("Invalid balance")
#     def check_balance(self):
#         print("Avaliable balance:Rs",self.balance)

# s=SBIATM()
# s.check_balance()
# s.withdraw(2000)
# s.check_balance()

# class UnionATM(SBIATM):
#     pass
# u=UnionATM()
# u.check_balance()


from abc import ABC,abstractmethod
class Person(ABC):
    def __init__(self,name,age,id):
        self.n=name
        self.a=age
        self.id=id
    @abstractmethod
    def display_detils(self):
        pass
class Doctor(Person):
    def Doctor(self,name,age,id,specialization):
        self.n=name
        self.a=age
        self.id=id
        self.s=specialization
        
    def display_Doctor(self):

        print("Name:",self.n)
        print("Age:",self.a)
        print("ID:",self.id)
        print("Specialization",self.s)
class Patient(Person):
    def Patient(self,name,age,id,disease):
        self.n=name
        self.a=age
        self.id=id
        self.d=disease
    def display_Patient(self):
        print("Name:",self.n)
        print("Age:",self.a)
        print("ID:",self.id)
        print("Disease",self.d)
class Hospital:
    def __init__(self):
        self.D=Doctor=[]
        self.P=Patient=[]

    def add_Doctor(self, D):
        self.Doctors.append(D)
        print("Doctor Added Successfully")

    def add_Patient(self, P):
        self.Patients.append(P)
        print("Patient Added Successfully")
