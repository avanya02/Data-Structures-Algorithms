#left rotation
def rotate(arr, d):
    n = len(arr)
    d = d%n      
    arr[:d] = reversed(arr[:d])
    arr[d:] = reversed(arr[d:])
    arr[:] = reversed(arr[:])
    return arr 

a = [1,2,3,4,5]
k = rotate(a, 2)
print(k)


#right rotation
def left_rotation(arr, d):
    n = len(arr)
    d = d%n
    arr[:] = reversed(arr[:])
    arr[d:] = reversed(arr[d:])
    arr[:d] = reversed(arr[:d])
    return arr

b = [1,2,3,4,5]
m = left_rotation(b, 2)
print(m)
