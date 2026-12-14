class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        maxP= 0

        for sell in range(1,len(prices)):
            # print(maxP, prices[sell], prices[buy])
            maxP = max(maxP, prices[sell] - prices[buy])
            if prices[sell] <= prices[buy]:
                buy = sell
        
        return maxP