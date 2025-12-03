# 🧮 Matrix Input and Display Program
row = int(input("Enter number of rows: "))
col = int(input("Enter number of columns: "))
mat = []

# Input matrix elements
for i in range(row):
    list1 = []
    for j in range(col):
        n = int(input(f"Enter element at row {i+1}, column {j+1}: "))
        list1.append(n)
    mat.append(list1)

# Display the matrix
print("\nMatrix:")
for i in range(row):
    for j in range(col):
        print(mat[i][j], end=" ")
    print()
