#check if the array is sorted or not
def check(arr):
    for x in range(1, len(arr)):
        if arr[x] < arr[x-1]:
            return False
    return True

a = [3,4,2,1,5]
print(check(a))
print(len(a))



