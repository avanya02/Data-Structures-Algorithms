#Given an array nums of size n and an integer k, find the length of the longest sub-array that sums to k. If no such sub-array exists, return 0.

def subarray(arr, k):
    
    max_length = 0
    
    for i in range(len(arr)):
        current_sum = 0
        current_length = 0

        for j in range(i, len(arr)):
            current_sum += arr[j] 
            current_length +=1 
            if current_sum == k:
                max_length = max(max_length, current_length)
    return max_length

a = [2,3,-2,2,10]
print(subarray(a, 12))

