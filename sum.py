# # def sum(name,*n):
# #     result=0
# #     for x in n:
# #         result=result+x
# #     print("the sum:",name,':',result)
# # sum('raju')
# # sum('tarun',10)
# # sum('yamraj',10,20,30)

# # def sum(name,*n):
# #     result=0
# #     for x in n:
# #         result=result+x
# #     print("the sum:",name,':',result)
# # sum(name='raju')
# # sum(name='tarun',10)
# # sum(name='yamraj',10,20,30)
# #  shows error


# # keyword variable length function
# # def display(**kwards):
# #     print("Record information:")
# #     for k,v in kwards.items():
# #         print(k,'..........',v)
# # display(name='durga',marks=100,age=20,city='delhi')
# # display(name='tarun',age=25,city='mumbai',phone=1234567890)
# # display(name='yamraj',age=30,city='kolkata',phone=9876543210)


# # Lambda function example
# # A lambda function is a small anonymous function that can take any number of arguments but can only have one expression.
# # It is often used for short, throwaway functions.  
# # print((lambda a,b: a+b)(10,20))  # Output: 30

# lastchar=lambda str:str[len(str)-1]
# print(lastchar("hello"))  # Output: o
# # The lambda function takes a string and returns its last character.

# def square(num):
#     return num * x
# mynums= [1, 2, 3, 4, 5]
# for x in mynums:
#     print(square(x))

# def square(num):
#     return num * 2
# mynums = [1, 2, 3, 4, 5]
# print(list(map(square, mynums)))  # Output: [2, 4, 6, 8, 10]


# def inspect(mystring):
#     if len(mystring) %2==0:
#         return"Even"
#     else:
#         return mystring[0]
# months = ['hello', 'world', 'python', 'is', 'great']
# print(list(map(inspect, months)))  # Output: ['Even', 'Even', 'Even', 'i', 'g']


# filter

# def check_even(num):
#     return num % 2 ==0:
# mynums=[1,2,3,4,5,6,7,8,9,10]
# print(list(filter(check_even, mynums)))  # Output: [2, 4, 6, 8, 10]

from functools import reduce
def multiply(x, y):
    return x * y
numbers= [1, 2, 3, 4]
product = reduce(multiply, numbers)
print(product)  # Output: 120