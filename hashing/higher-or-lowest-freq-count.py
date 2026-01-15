def count(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0)+1

    highest = max(freq, key = freq.get)
    lowest = min(freq, key = freq.get)
    return (highest, lowest)

ar= [1,5,3,2,1,2]
print(count(ar))