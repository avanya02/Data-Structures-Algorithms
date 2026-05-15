#sort the array of 0's, 1's, and 2's without using sort function
#Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue. We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively. You must solve this problem without using the library's sort function.

def sorty(arr):
    count0 = 0
    count1 = 0
    count2 = 0
    for i in range(len(arr)):
        if arr[i] == 0:
            count0 += 1
        elif arr[i] == 1:
            count1 += 1
        else:
            count2+=1
    j = 0
    for _ in range(count0):
        arr[j] = 0
        j+=1
    for _ in range(count1):
        arr[j] = 1
        j+=1
    for _ in range(count2):
        arr[j] = 2
        j+=1
    return arr

a = [1,2,1,1,2,0,2,0]
print(sorty(a))

        
#Method 2: Dutch National Flag Algorithm

def sort2(arr):
    low = 0
    mid = 0
    high = len(arr) - 1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1

        elif arr[mid] == 1:
            mid += 1

        else:  # arr[mid] == 2
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1

    return arr

b = [1,2,1,2,0,0]
print(sort2(b))  
