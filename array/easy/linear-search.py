def search(arr, num):
    for i in range(len(arr)):
        if arr[i] == num:
            return True 
        
    return False

a = [3,4,2,6,4]
print(search(a, 4))