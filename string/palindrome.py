def pal(str):
    low = 0
    high = len(str)-1
    while low<high:
        if str[low] != str[high]:
            return False
        low +=1
        high-=1
    return True
    
a = 'abba'
print(pal(a))   

##2
def pally(string):
    return string == string[::-1]

b = 'bhad'
print(pally(b))