#best time to buy and sell stock. given an array of prices of stock, best time to make maximum profit by buying and selling the stock

def stock(arr):
    min_price = arr[0]
    max_profit = 0
    for i in range(1, len(arr)):
        if arr[i] < min_price:
            min_price = arr[i]
        else:
            profit = arr[i] - min_price
            max_profit = max(max_profit, profit)
    return max_profit

a = [2,4,2,8,1]
print(stock(a))
            

