class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        [3,2,4,6]

        [1, 3, 6, 24]

        """
        arr = [1 for n in nums]
        prefix = 1
        for i in range(len(nums)):
            arr[i] = prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            arr[i] *= postfix
            postfix *= nums[i]
        return arr

            
