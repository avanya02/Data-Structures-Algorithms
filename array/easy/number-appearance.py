#return the element that appears exactly only once
def appears(arr):
    res = 0
    for x in arr:
        res ^= x 
    return res

a = [1,2,1,3,3]
print(appears(a))