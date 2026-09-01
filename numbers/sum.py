#create a function to calculate sum of digits until it become  a single digit. 

def sum_to_single_digit(num):
  while num>=10:
    total = 0

    while num>0:
     total += num%10
     num //= 10
    return total

a = 243
print(sum_to_single_digit(a))