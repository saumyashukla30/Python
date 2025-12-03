count = 0  # Global variable

def bubble_sort(arr):
    global count  # Declare that we are using the global count
    count = 0  # Reset count to 0 at the start
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                count += 1
    return count  # Return after full sort

arr = [64, 34, 25, 12, 22, 11, 90]
swap_count = bubble_sort(arr)
print("no of swaps:", swap_count)
print("Sorted array:", arr)
