class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for indx, val in enumerate(nums):
            left, right = indx + 1, len(nums) - 1
            if indx > 0 and val == nums[indx - 1]:
                continue
            while left < right:
                if val + nums[left] + nums[right] > 0:
                    right -= 1
                elif val + nums[left] + nums[right] < 0:
                    left += 1
                else:
                    res.append([val, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        return res