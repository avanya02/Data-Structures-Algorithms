def move_zeroes(arr):
    left = 0 
    for right in range(len(arr)):
        if arr[right] != 0:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
    return arr 


a = [3,4,0,1,2,0]
print(move_zeroes(a))

'''dry run

left = 0, right =0 
value = 3 -> swap
left = 1, right = 1
value = 4 -> swap  
left = 2, right = 2
left = 2, right = 3
value = 1 
0,1 -> swap  
[3,4,1,0,2,0]
left = 3, right = 4
value = 2 => swap  
[3,4,1,2,0,0]
left = 4, right = 5
value = 0 => no swap    '''