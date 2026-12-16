class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
    def helper(self, nums):
        rob0, rob1 = 0, 0
        for num in nums:
            temp = rob0
            rob0 = rob1
            rob1 = max(rob1, temp + num)
        return rob1