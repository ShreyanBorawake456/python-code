def linear_search(arr,item):
    for i in range(len(arr)):
        if arr[i] == item:
            print(i)
            
    return -1 

arr = [12.30,40,50,100,56]
linear_search(arr, 56)

#not need of sorted array    