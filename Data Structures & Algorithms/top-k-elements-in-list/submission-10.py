class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for i in range(len(nums) + 1)]
        count = {}
        res = []
        for num in nums:
            count[num] = count.get(num, 0) + 1
        for num, coun in count.items():
            bucket[coun].append(num)
        for i in range(len(bucket) - 1, -1, -1):
            for n in bucket[i]:
                if k > 0:
                    res.append(n)
                    k -= 1
        return res