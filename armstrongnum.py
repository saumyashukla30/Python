n = int(input("Enter a number: "))
Num = n
num = 0
temp = n

while temp > 0:
    digit = temp % 10
    num += digit ** 3
    temp = temp // 10

print("num is:", num)

if num == Num:
    print(Num, "is an Armstrong Number")
else:
    print(Num, "is not an Armstrong Number")
       
  
    




