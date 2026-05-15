#Find the missing number in an array of size n-1 containing numbers from 1 to n
def missing(arr, n):
    for i in range(1,n+1):
        flag = 0
        for j in range(len(arr)):
            if arr[j] == i:
                flag +=1 
                break
        if flag == 0:
            return i   

a = [1,2,3,4]
print(missing(a, 5))  
        
        