class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        find the starts of all sequences (no number that's 1 less)
        - calculate maxLength 
        """
        maxLength = 0
        for n in nums:
            length = 1
            while n - 1 in nums:
                n -= 1
            while n + 1 in nums:
                length += 1
                n += 1
            maxLength = max(maxLength, length)
        return maxLength
