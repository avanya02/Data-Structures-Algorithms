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



def count_ones(arr):
    max_ones = 0
    current = 0
    for i in arr:
        if i == 1:
            current += 1
            max_ones = max(max_ones, current)
        else:
            current = 0
    return max_ones

b= [1,2,2,1,1,1,2]
print(count_ones(b))
