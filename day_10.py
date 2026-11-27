def greet():
    a=10
    b=20
    c=a+b
    for i in range(1,3):
	    print("Welcome")
greet() #hey
greet()
greet()
greet()
greet()

# for i in range(1,3):
# 	print("Welcome")



def add(a:int,b:list): #a,b parameters
    return a+b #value return carries some value
print(add(10,20))#Args

# add(10,20)
# engineering calculator

num=int(input("Enter a digit:"))
temp=num
# 1234
count=0
if num==0:
     count=1
     print(count)
else:    
    while temp!=0:
        temp=temp%10
        sum+=temp
        temp//10
    print(sum)