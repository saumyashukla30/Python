# # sort the array using bubble sort insertion sort selection sort(Leetcode)
# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         # Last i elements are already sorted
#         for j in range(0, n - i - 1):
#             # Swap if the element found is greater than the next
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]

# # Example usage
# arr = [64, 34, 25, 12, 22, 11, 90]
# bubble_sort(arr)
# print("Sorted array:", arr)




def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]  # Current element to be compared
        j = i - 1
        # Move elements of arr[0..i-1], that are greater than key,
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key  # Insert the key at the correct location
    return arr

def insertion_sort(arr):
    for i in range(0, len(arr)):
        min=i
        for j in range(i+1,len(arr)):
            if arr[j]<min:
                min=arr[j]
            arr[i],min=min,arr[i]

    return arr[i]