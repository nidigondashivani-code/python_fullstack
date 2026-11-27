# l=["shreya",30,2.789,True,3+1j,{2,3,4},("Mangoes","kiwi")]
# print(l[6])

# # age = int(input("Enter age: "))

# name="sneha"
# s_name="neha"

# print(f"{name} my name,her name {s_name}",sep="-")
# print(name,s_name,sep="-")
# print(name,end="$")
# print("jghfukhfi\t \ngydjkhfkkfjklgfiusdofh")
# print("""
# My name is shivani,
# i am from jangoan,
# i love coding,
#    i love python.

# """)

# #Arithmetic operator

# a=10.0
# b=5
# print("Addition",a+b)

# a= 10 
# b=2
# print("Division:",a/b)

# a=9
# b=2
# print("floor division:",a//b)

# c=7
# d=2
# print("modulus",c%d)

# a=0
# a+=1
# a+=1
# print(a)



# for i in range(1, 11):    
#     if i == 6:
#        break   
#     print(i)


# for i in range(1, 11):     
#     if i == 5:        
#       continue    
    
#     print(i)

# for i in range(1, 6):    
#     if i == 3:        
#         print("hello")    
#     print(i)


# def greet():
#     for i in range(1,11):
#         pass   
#     print("Welcome to Python")
# greet()

# def details():
#     name=input("Enter name:")
#     age=int(input("Enter Age:"))
#     print(name)
#     print(age)

# def detail():
#     for i in range(1,5):
#         if i==1:
#             details()  
#         break
# detail()
# detail()
# detail()
# detail()
# detail()


# def square(n:int):
#     print("Welcome to square function!:)")    
#     return n * n
# result = square(5)
# print(square(5))


# def display():       
#     print("This is a User Defined Function")
# print(display())


# class Student:
#    def method(self,name,age):
#      name="python"
#      age=99
#      print(name)
#      print(age)
# s1=Student()
# s1.method("java",500)

# class python:
#      def __init__(self,name,age):
#            self.name=name
#            self.age=age
# s1=python("python",300) 
# print(s1.name)
# print(s1.age)


# class Student:
#    def __init__(self,name,marks):
#       self.n=name
#       self.m=marks
#    def display(self): 
#        print("Name:",self.n)
#        print("Marks:",self.m)
# s=Student("Python",98)
# s.display()


# class Bank:
#    def __init__(self):
#      self.__balance=5000
#    def show(self):
#        print(self.__balance)
# b=Bank()
# b.show() 



class Student:
  def __init__(self):
    self._name="python"
  
class college(Student):
   def show(self):
       print(self._name)
c=college()
c.show()












