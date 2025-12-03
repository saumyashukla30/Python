text=input('Enter an alphanumeric string')
nums=[]
for x in text:
    if x in "0123456789":
        nums.append(int(x))
print("The numbers in the string are:", nums)