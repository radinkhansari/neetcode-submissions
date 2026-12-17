class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        minF, maxF = 1, 1
        res = max(nums)
        for num in nums:
            if num == 0:
                minF, maxF = 1, 1
                continue
            else:
                temp = minF
                minF = min(minF * num, maxF * num, num)
                maxF = max(temp * num, maxF * num, num)
            res = max(res, maxF)
        return res