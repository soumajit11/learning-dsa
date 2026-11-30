class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxp = 0
        l=0
        r=0
        pro=0
        while r<len(prices):
            profit = prices[r] - prices[l]
            if profit >= 0:
                pro = max(pro, profit)
                r+=1
            else:
                pro = max(pro, profit)
                l+=1
        return pro