class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        """
        windows where sum == target
        once that's reached keep incrementing l till 
        """
        l, r = 0, 0
        add = 0
        minL = float('inf')
        while r < len(nums):
            if add < target:
                print("adding ", nums[r])
                add += nums[r]
                r += 1
            elif add >= target:
                minL = min(minL, r - l)
                add -= nums[l]
                l += 1
            print(add)

        while add >= target:
            minL = min(minL, r - l)
            print("minL", minL)
            add -= nums[l]
            l += 1
        return 0 if minL == float('inf') else minL
                
