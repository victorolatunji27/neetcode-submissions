'''
Understand:
    input: int array
    output: max profit or 0
    edge cases:

Match:
    arrays manipulation

Plan:
    1. create max profit and min price ints
    2. set int[0] = to min price and loop through int. 
        a. if int[i] < min_price, min price = int[i]
    3. set max_proft to 0 and loop through int
        a. start loop at min_price + 1
        b. if int[i] - min_price > max profit, max_profit = int[i]
    4. return max_profit
Implement:
'''

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_price = float('inf')

        for price in prices:
            if price < min_price:
                min_price = price
                
            profit = price - min_price

            if profit > max_profit:
                max_profit = profit
        
        return max_profit


        

'''
Review:


Evaluate:

'''