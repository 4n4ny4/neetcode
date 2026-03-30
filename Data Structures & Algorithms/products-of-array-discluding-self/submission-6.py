class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        p = 1
        for i in range(len(nums) - 1):
            p *= nums[i]
            prefix.append(p)
        
        suffix = [1] * len(nums)
        s = 1
        for i in range(len(nums) - 1, 0, -1):
            s *= nums[i]
            suffix[i-1] = s
        
        for j in range(len(nums)):
            nums[j] = prefix[j] * suffix[j]
        
        return nums