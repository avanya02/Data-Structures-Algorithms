def count_odd_even(arr):
    even = odd =0
    for i in range(len(arr)):
        if i%2==0:
            even+=1
        else:
            odd+=1
    return f"odd: {odd}, even: {even}"

arr = [1,1,1,3,3,4]
print(count_odd_even(arr))