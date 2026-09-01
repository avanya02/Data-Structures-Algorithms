#reverse string
def rev_string(s):
    return s[::-1]

a = 'huef'
print(rev_string(a))

##reverse a number
def rev_number(num):
    rev_num = 0
    while num > 0:
        digit = num%10
        rev_num = (rev_num*10)+digit
        num//=10
    return rev_num
b = 123 
print(rev_number(b))

#find duplicates
def dup(arr):
    d = []
    for i in range(len(arr)-1):
        for j in range(i+1, len(arr)):
            if arr[j] == arr[i] and arr[j] not in d:
                d.append(arr[j])
    return d      
s = [1,2,3,3,3,6]
print(dup(s))

#frequency count
def freq(arr):
    f = {}
    for item in arr:
        f[item] = f.get(item,0)+1
    return f
p = [2,3,4,4,2,3,1]
print(freq(p))

#two sum
def two_sum(arr, target):
    for i in range(len(arr)-1):
        for j in range(i+1, len(arr)):
            if arr[i] + arr[j] == target:
                return (arr[i], arr[j])
    return 0 
ar = [1,2,2,4]
t = 4
print(two_sum(ar, t))