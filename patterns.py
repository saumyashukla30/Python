choice=int(input("Enter 1: for rectangle pattern,2:for pyramid,3 for diamond: "))
if choice==1:
    n = int(input("Enter the number of rows: "))
    for i in range(n):
        for j in range(n):
            print("*", end=" ")
        print()
elif choice==2:
    n = int(input("Enter the number of rows: "))    
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end=" ") 
        for j in range(2 * i + 1):
            print("*", end=" ")
        print()
elif choice==3:
    n = int(input("Enter the number of rows: "))
    # Upper part of the diamond
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end=" ")
        for j in range(2 * i + 1):
            print("*", end=" ")
        print()
    # Lower part of the diamond
    for i in range(n - 2, -1, -1):
        for j in range(n - i - 1):
            print(" ", end=" ")
        for j in range(2 * i + 1):
            print("*", end=" ")
        print()
else:
    print("Invalid choice! Please enter 1, 2, or 3.")
    


