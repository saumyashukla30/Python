n = int(input("Enter a number: "))
sum = 0

i = 1
while i < n:
    if n % i == 0:
        sum += i
    i += 1

if sum == n:
    print(n, "is a Perfect Number")
else:
    print(n, "is not a Perfect Number")
