class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        goal = len(nums)
        for i in range(len(nums)):
            goal += (i - nums[i])
        return goal