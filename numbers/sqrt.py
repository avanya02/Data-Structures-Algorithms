#check if number has a perfect square root
import math

def per_sq(n):
    return math.isqrt(n)**2 == n


a = 7
print(per_sq(a))
