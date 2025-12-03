n = int(input("Enter a number: "))
Num = n
sum = 0

while n > 0:
    digit = n % 10
    fact = 1
    i = 1
    while i <= digit:
        fact *= i
        i += 1
    sum += fact
    n = n // 10

if sum == Num:
    print(Num, "is a Strong Number")
else:
    print(Num, "is not a Strong Number")
