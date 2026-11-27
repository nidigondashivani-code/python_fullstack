# class Student:
#     def method(self,name,age):
#         self.n=name
#         self.a=age
        
#     def task(self):
#         print(self.n)
#         print(self.a)
# s1=Student()
# s1.method("java","23")
# s1.task()

class Student:
    def __init__(self,math_marks,se_marks):
        self.mm=math_marks #bio
        self.sem=se_marks
    def show(self):
        print(self.mm) #department ece and cse  print(subjects) each dep 3 sub

        print(self.sem)
    def method(self,name,age):
        self.n=name 
        self.a=age #marks se=65,java=23,cosm=19 print(se-passed\njava passed\n cosm failed)
        
    def task(self):
        print(self.n)
        print(self.a)
s1=Student(21,99)

s1.method("java","23")
s1.task()
s1.show()

