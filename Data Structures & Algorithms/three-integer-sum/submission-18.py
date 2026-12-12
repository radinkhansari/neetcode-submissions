class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for indx, val in enumerate(nums):
            left, right = indx + 1, len(nums) - 1
            if indx > 0 and nums[indx] == nums[indx - 1]:
                continue
            while left < right:
                threeSum = val + nums[left] + nums[right]
                if threeSum == 0:
                    res.append([val, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif threeSum < 0:
                    left += 1
                else:
                    right -= 1
        return res
