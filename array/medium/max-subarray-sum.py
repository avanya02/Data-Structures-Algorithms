def maxSubArray(nums):
        max_sum = nums[0]
        current_sum = nums[0]
        
        for i in range(1, len(nums)):
            current_sum = max(nums[i], nums[i]+current_sum)
            max_sum = max(current_sum, max_sum)
        print(current_sum, max_sum)   
        return max_sum


arr = [-1,2,1,-5,4]
print(maxSubArray(arr))     