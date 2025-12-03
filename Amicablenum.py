a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

sum1 = 0
i = 1
while i < a:
    if a % i == 0:
        sum1 += i
    i += 1

sum2 = 0
j = 1
while j < b:
    if b % j == 0:
        sum2 += j
    j += 1

if sum1 == b and sum2 == a:
    print(a, "and", b, "are Amicable Numbers")
else:
    print(a, "and", b, "are not Amicable Numbers")
