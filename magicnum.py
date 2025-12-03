a = int(input("Enter first number: "))
count = 0
sum1 = 0
i = 1
while i < a:
    if a % i == 0:
        count += 1
        sum1 += i
    i += 1
print("The sum is", sum1)
print("The count is", count)
if sum1 == 1:
    print(a, "is a Magic Number")
else:
    print(a, "is not a Magic Number")