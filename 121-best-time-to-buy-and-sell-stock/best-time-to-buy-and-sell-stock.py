class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        buy=prices[0]
        ans=0
        for i in range(1,len(prices)):
            profit=prices[i]-buy
            if profit<0:
                buy=prices[i]
            else:
                ans=max(ans,profit)
        return ans


        