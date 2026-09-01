#two-sum problem
# Given an array arr and a target, return indices of two numbers such that they add up to target.

#brute-force approach
def target_sum(arr, target):
    for i in range(len(arr)-1):
        for j in range(i+1,len(arr)):
            if arr[i] + arr[j] == target:
                return i,j
    return None

a =[2,5,5,11]
print(target_sum(a, 13))
 
#by using hashmap

def hashmap(arr, target):
    seen = {}
    for i, num in enumerate(arr):
        need = target - num 
        if need in seen:
            return seen[need], i   
        seen[num] = i   
    return None

b = [2,7,11,15]
print(hashmap(b, 9))

#two pointer approach

def pointer(arr, target):
    arr.sort()
    l = 0
    r = len(arr)-1
    while l < r:
        sum = arr[l] + arr[r]
        if sum == target:
            return l,r
        elif sum > target:
            r -= 1
        elif sum < target:
            l+=1
    return None

z =  [2,7,11,15]
print(pointer(z, 9))