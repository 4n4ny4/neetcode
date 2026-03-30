class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        incremement by anything 2 <= i < len(nums) - i - 1
        = rob(nums[i] + 2) + rob(len(nums) - i - 1)

        """
        num1, num2 = 0,0
        for n in nums:
            temp = num2
            num2 = max(num2, num1 + n)
            num1 = temp
        return num2