class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_mult = [1 for i in range(len(nums))]
        right_mult = [1 for i in range(len(nums))]
        res = []
        for i in range(len(nums) - 1):
            left_mult[i + 1] = left_mult[i] * nums[i]
        for i in range(len(nums) - 1, 0, -1):
            right_mult[i -1] = right_mult[i] * nums[i]
        for i in range(len(nums)):
            res.append(right_mult[i] * left_mult[i])
        return res
