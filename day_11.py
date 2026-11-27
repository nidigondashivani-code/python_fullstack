# def add(a:int,b:list,c:int=35): #a,b parameters
#     d=a+b+c
#     return d #value return carries some value 
# print(add(10,20,40))#Args


# def details():
#     name=input("Enter name:")
#     age=int(input("Enter Age:"))
#     return name , age

# def detail():
#      for i in range(1,5):
#          if i==1:
#             print(details())
#          break
# detail()


# def greet(name:str):    
#     print("Hello", name)
# greet("shivani")


# paragraph="""" 
#            I am shivani.
#            I am learning python currently.
# I know java programming previously."""
# print(paragraph)

# class Shiva:
#    def method(self,name,age):
#      self.n=name
#      self.a=age
#      print(name)
#      print(age)
# s=Shiva()
# s.method("shivaprasad","21")
# print(s.n)


# Railway Ticket Booking
# Requirements
# Book Ticket
# Cancel Ticket
# View Ticket
# Exit
# Use:
# Functions
# While loop
# If-else
ticket={}
def rail():
    print("==========Railway Ticket Booking==========")
rail()
def Book_Tic():
    print("==========Book Tickets==========")
    name=input("enter your name:")
    age=int(input("enter your age:"))
    train=input("enter train name:")
    journey_date=input("enter your journey date:")
    ticket_id=int(input("ticket_id:"))
    ticket={
        "Name":name, 
        "Age":age, 
        "Train":train, 
        "Journey":journey_date, 
        "Ticket_id":ticket_id
        }
    print(ticket)
    print("\ntickets booked successfully")

def Cancel_Tic():
    print("==========Cancel Tickets==========")
    n=int(input("enter your ticket_id:"))
    if n in ticket:
        ticket.remove(n)
        print("Ticket cancelled succesfully")
    else:
        print("Ticket not found")

def View_Tic():
    print("==========View Tickets==========")
    if n in ticket:
        n=int(input("enter ticket_id:"))
        print("ticket details",ticket_id)
    else :
        print("ticket not found")
while True:
    rail()
    print("========================")
    print("1.Book Tickect")
    print("2.Cancel Tickect")
    print("3.View Tickect")
    ch=int(input("enter your choice:"))
    if ch==1:
        Book_Tic()
    elif ch==2:
        print(Cancel_Tic())
    elif ch==3:
        print(View_Tic())
    else:
        print("invalid choice")