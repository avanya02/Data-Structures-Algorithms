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
