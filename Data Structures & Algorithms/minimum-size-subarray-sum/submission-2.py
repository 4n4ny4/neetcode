class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        add = 0
        minL = float('inf')
        for r in range(len(nums)):
            add += nums[r]
            while add >= target:
                minL = min(minL, r - l + 1)
                add -= nums[l]
                l += 1
            
        return minL if minL != float('inf') else 0


