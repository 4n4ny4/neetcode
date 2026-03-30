class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(nums):
            rob1 = 0
            rob2 = 0
            for n in nums:
                temp = rob2
                rob2 = max(rob1 + n, rob2)
                rob1 = temp
            return rob2
        
        return max(helper(nums[1:]), helper(nums[:-1]), nums[0])


        