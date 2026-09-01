def same_consec(arr):
    same = []
    i =0 
    while i<len(arr)-1: 
        if arr[i] == arr[i+1]:
            same.append(arr[i])
            
            while i < len(arr)-1 and arr[i] == arr[i+1]:
                same.append(arr[i+1])
                i+=1
        i+=1
            
    return same

a = [1,2,3,3,3,6,2,2]
print(same_consec(a))
