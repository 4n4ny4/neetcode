class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # bucket sort
        hashmap = [0] * 3
        for n in nums:
            hashmap[n] += 1
        k = 0
        for i in range(len(hashmap)):
            for j in range(hashmap[i]):
                nums[k] = i
                k += 1
        return nums

        