class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        minPrice = float('inf')
        maxProf = 0
        for right in range(len(prices)):
            if prices[right] < minPrice:
                minPrice = prices[right]
            maxProf = max(maxProf, prices[right] - minPrice)
        return maxProf