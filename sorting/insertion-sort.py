def insertion(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1  
        while(j>=0 and arr[j] > key):
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key  
    return arr  
ar = [5,3,2,7,5]
print(insertion(ar))

#by recursion
def rec_insertion(arr, n = None):
    if n is None:
        n = len(arr)
    
