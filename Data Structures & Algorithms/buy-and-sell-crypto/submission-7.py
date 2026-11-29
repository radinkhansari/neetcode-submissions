class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = float('inf')
        maxProf = 0
        for price in prices:
            if price < minPrice:
                minPrice = price
            diff = price - minPrice
            maxProf = max(maxProf, diff)
        return maxProf