class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        - find the start of the longest consecutive sequence (that num - 1 shouldn't be in nums)
        - for each start calculate the longest seq and compare to max
        """
        max_seq = 0
        for n in nums:
            while n - 1 in nums:
                n -= 1
            seq = 1
            while n + 1 in nums:
                n += 1
                seq += 1
            max_seq = max(max_seq, seq)
        return max_seq

            

