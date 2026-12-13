class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums) 
        res, count = 0, 0
        for num in nums:
            count = 1
            if num - 1 in numSet:
                continue
            while num + 1 in numSet:
                count += 1
                num += 1
            res = max(res, count)
        return res