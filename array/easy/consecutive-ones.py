#maximum consecutive ones
def consecutive(arr):
    total_max = 0
    current = 0
    for x in arr:
        if x == 1:
            current += 1
            total_max = max(total_max, current) 
        else:
            current = 0
    return total_max

a = [0,1,1,0,1]
print(consecutive(a))
