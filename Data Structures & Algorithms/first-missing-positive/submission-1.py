class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        """
        """
        max_val = len(nums) + 1
        buckets = [0] * ((max_val//32) + 1)
        for n in nums:
            if n < max_val:
                remainder = n % 32
                index = n // 32
                buckets[index] = buckets[index] | (1 << remainder)
        
        for i in range(1, max_val):
            index = i // 32
            remainder = i % 32
            bitmask = 1 << remainder
            if buckets[index] & bitmask == 0:
                return i
        return max_val




