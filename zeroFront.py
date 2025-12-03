# shift all the zero at front and end
arr=[3,0,5,4,0,7,0]
j=0
zero=[]
non_zero=[]
for i in range(len(arr)):
    if arr[i]==0:
        zero.append(arr[i])
    