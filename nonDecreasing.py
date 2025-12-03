arr=[1,1,4,2,1,3]
n=len(arr)

count=0
for i in range(n-1):
        if arr[i]>arr[i+1]:
            count+=1

print("number is",count)
