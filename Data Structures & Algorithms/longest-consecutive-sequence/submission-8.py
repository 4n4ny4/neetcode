class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        - find longest consecutive sequence from arr (don't have to be originally consecutive)
        - for each num in the array:
            - find the starts of consecutive sequences
            - convert arr to set
            - for each num in arr if num - 1 doesn't exist, its a potnetial start
            - 
        """
        if not nums:
            return 0
        nums = set(nums)
        longestSequence = 1
        for n in nums:
            if n - 1 not in nums:
                next = n + 1
                l = 1
                while next in nums:
                    l += 1
                    next += 1
                    longestSequence = max(longestSequence, l)
        return longestSequence
