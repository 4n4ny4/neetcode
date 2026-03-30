class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        maxCounts = 0
        totalK = nums.count(k)
        for v in range(1, 51):
            if v == k:
                continue
            curr = 0
            for num in nums:
                if num == v:
                    curr += 1
                elif num == k:
                    curr -= 1
                curr = max(0, curr)
                maxCounts = max(maxCounts, curr + totalK)
        return maxCounts

            


            
            
