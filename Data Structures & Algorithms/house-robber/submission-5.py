class Solution:
    def rob(self, nums: List[int]) -> int:
        rob0, rob1 = 0, 0
        for num in nums:
            temp = rob0
            rob0 = rob1
            rob1 = max(rob1, temp + num)
        return rob1