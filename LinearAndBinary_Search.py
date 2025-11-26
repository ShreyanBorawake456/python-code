def linear_search(arr,target):
    for i in range(len(arr)):    #iska matlab sare lenth numbers i me store honge
        if arr[i] == target:
            print(arr[i])
    return -1

def binary_search(arr,left,right,target):
    
    if left<=right:
         mid = (left+right)//2
    if arr[mid] == target:
        print(arr[mid])
    elif arr[mid] > target:
        return binary_search(arr,left,right-1,target)
    elif arr[mid] < target:
        return binary_search(arr,left+1,right,target)

    else:
        return -1

arr = [10,20,30,40,50]
linear_search(arr,30)
binary_search(arr,0,len(arr)-1,40)
