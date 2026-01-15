def partition(arr, low, high):
    pivot = arr[low]
    i = low + 1 

    for j in range(low+1, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i+=1
    arr[low], arr[i-1] = arr[i-1], arr[low]
    return i-1   

def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p)  
        quick_sort(arr, p+1, high)
    

arr = [4,8,1,3,2]
quick_sort(arr, 0, 5)
print(arr)