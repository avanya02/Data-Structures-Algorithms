#Given an array nums of size n, return the majority element. The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

def majority(arr):
    n = len(arr)
    m = n//2
    for x in arr:
        count = 0
        for j in arr:
            if j == x:
                count +=1
        if count > m:
            return x
    return None

a = [1,2,2,2,4]
print(majority(a))
        

#by using hashing

def hashing(arr):
    count ={}
    n = len(arr)//2
    for num in arr:
        count[num] = count.get(num, 0) +1
    for element, freq in count.items():
        if freq > n:
            return element
    return None

b = [2,4,4,4,4,2,1]
print(hashing(b))