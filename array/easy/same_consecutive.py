def same_consec(arr):
    same = []
    for i in range(len(arr)-1):
        if arr[i] == arr[i+1]:
            same.append([arr[i], arr[i+1]])
            
    return same

a = [1,2,3,3,3]
print(same_consec(a))
