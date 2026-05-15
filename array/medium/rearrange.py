#rearrange elements by sign
def rearrange(arr):
    n = len(arr)
    res = [0] *n
    pos = 0
    neg = 1
    for num in arr:
        if num > 0:
            res[pos] = num
            pos += 2
        else:
            res[neg] = num
            neg += 2
    return res 

a = [3,1,-2,-5,2,-4]
print(rearrange(a))