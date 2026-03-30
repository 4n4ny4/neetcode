class Solution:
    # [2, 1, 2, 4]
    # k = 2
    # if num == k add 1 or n - k in pref array
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = 0
        hmap = defaultdict(int)
        hmap[0] = 1
        res = 0
        for i in range(len(nums)):
            prefix += nums[i]
            res += hmap.get(prefix - k, 0)
            hmap[prefix] += 1
        return res
            

        # [-1, -2, -1]
