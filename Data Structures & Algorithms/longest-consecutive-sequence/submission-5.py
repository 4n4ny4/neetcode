class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        s = set()
        for i in range(len(nums)):
            s.add(nums[i])
        maxSequence = 1
        for i in range(len(nums)):
            if nums[i] - 1 in s:
                continue
            currMax = 1
            n = nums[i] + 1
            while n in s:
                currMax += 1
                n += 1
            maxSequence = max(currMax, maxSequence)
        return maxSequence
            
