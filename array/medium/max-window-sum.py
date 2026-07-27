#max sum with given number of elements

def max_sum(arr, window_size):
    window_sum = sum(arr[:window_size])
    max_window_sum = window_sum

    for i in range(window_size, len(arr)):
        window_sum = window_sum - arr[i - window_size] + arr[i]
        max_window_sum = max(max_window_sum, window_sum)
    return max_window_sum



arr = [20,2,3,4,5,6,20]
print(max_sum(arr, 3))