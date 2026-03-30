class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        __ ___ ___ ___
        """
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        if len(nums) == 3:
            return max(nums[0] + nums[2], nums[1])
        
        cache = [0] * len(nums) 
        cache[len(nums) - 1] = nums[len(nums) - 1]
        cache[len(nums) - 2] = max(nums[len(nums) - 2], nums[len(nums) - 1])
        cache[len(nums) - 3] = max(nums[-3] + cache[len(nums) - 1], cache[len(nums) - 2])
        for i in range(len(nums) - 4, -1, -1):
            cache[i] = max(nums[i] + cache[i+2], cache[i+1])
        print(cache)
        return cache[0]

