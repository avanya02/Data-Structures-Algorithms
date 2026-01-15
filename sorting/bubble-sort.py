def bubble(arr):
    n = len(arr)
    for i in range(n):
        did_swap = 0
        for j in range(0, n-i-1):
            
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] =  arr[j+1], arr[j]
                did_swap += 1
        if did_swap == 0:
         break   
        
    return arr  

ar = [2,4,1,5,3]
print(bubble(ar))


#by recursion
def bubble_rec(arr, n=None):
   if n is None:
      n = len(arr)
   if n <= 1:
      return arr
   for i in range(n-1):
      if arr[i] > arr[i+1]:
         arr[i], arr[i+1] = arr[i+1], arr[i]
   return bubble_rec(arr, n-1)
   
a = [4,6,2,4,1,3]
print(bubble_rec(a))

