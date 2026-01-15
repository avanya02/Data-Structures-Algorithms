#in-place method
def duplicates(arr):
    i = 0
    for j in range(1,len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j] 
    print(i) 
    return arr

a = [1,3,4,4,3,1,0,5,6]
print(duplicates(a))
#print(a[:k])

# by using extra array
def dupe(arr):
    return list(set(arr))

a = [2,4,4,3]
print(dupe(a))

###
def dupp(arr):
    ar2 = []
    for i in range(len(arr)):
        if arr[i] not in ar2:
            ar2.append(arr[i])

    return ar2

a = [2,3,1,2,3]
print(dupp(a))