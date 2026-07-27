def largest(arr):
    lar = arr[0]
    n = len(arr)
    for i in range(1, n):
        if arr[i] > lar:
            lar = arr[i]
    return lar 

ar = [4,2,3,1,5,6]
print(largest(ar))


#second-largest
def sec_largest(arr):
    n = len(arr)
    lar = sec_lar = arr[0]
    for i in arr:
        if i > lar:
            sec_lar = lar
            lar = i   
        elif lar > i > sec_lar:
            sec_lar = i   
    return sec_lar

a = [3,2,1,5]
print(sec_largest(a))
        

def sec_lar(arr):
    lar = sec = 0
    for i in arr:
        if i > lar:
            sec = lar
            lar = i

        elif lar>i>sec:
            sec = i
    return sec



