# age =  int(input("Enter your age:"))
# citizen = input("Enter your citizenship:")
# marks=int(input("Enter Marks:"))
# if age >= 18:#true
#     if citizen=="Jangoan": #false
#         print("Eligible to Vote")
#     else:
#         print(f"You are belongs to{citizen}")
# else:
#     print(f"You are not eligible to vote. your age{age} is must above 18")

# if age>=18 and citizen=="Jangoan":
#      print(f"you are eligible to vote,your citizenship is matched.{citizen}")
# else:
#      print(f"You are not eligible to vote and may be citizenship is not matched {citizen}")
# if marks>=80:#True
#     print("Grade A")
# if marks <=70 and marks >= 60:#False
#     print("Grad B")
# if marks <=60 and marks >=50:#False
#     print("Grad C")
# else:#True
#     print("Grade D")

marks = int(input("Enter Marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
elif marks >= 35:
    print("Pass")
else:
    print("Fail")
