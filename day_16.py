# numbers = [i for i in range(1, 6) if i%2==0]
# print(numbers)
# num=21
# result= "True" if num%2==0 else "False" 
# print(result)

# numbers = ["True"if i%2==0 else"False" for i in range(1, 6)]
# print(numbers)

# numbers = [f"True->{i}"if i%2==0 else f"False->{i}" for i in range(1, 6)]
# print(numbers)

# sq=[]
# for i in range(1,11):
#     sq.append(i*i)
# print(sq)

# square=[i*i for i in range(1,11)]
# print(square)



#tuple comprehesion


#set comprehension

numbers = [1,2,2,3,3,4,5,5]
print(set(numbers))

res={i for i in numbers}
print(res)

#dictionary comprehension

numbers={i:i**3  for i in range(1,11)} 
print(numbers)

students = ["Asha","Rahul","Kiran"]
# enumerate lo aa variable in iterable cheyali and akkada nunchi start cheyalii
student_dict = { :name for i,name in enumerate(students,1)}

print(student_dict)

