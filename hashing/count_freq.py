#without hashing 
def freq(n, arr):
    count = 0
    for i in range(len(arr)):
        if arr[i] == n:
            count += 1
    return count   

arr = [1,2,3,1,3]
print(freq(3, arr))

#number hashing
def count(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
    return(freq)

p = [1,4,3,7,2,4]
print(count(p))

#character hashing
def hashing(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq 
f = 'hello'
print(hashing(f))