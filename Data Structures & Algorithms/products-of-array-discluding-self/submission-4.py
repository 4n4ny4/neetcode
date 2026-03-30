class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 1, 2, 8]
        # [.        , 8]
        res = [1 for i in range(len(nums))]
        for i in range(len(nums) - 1):
            res[i + 1] = res[i] * nums[i]
        print(res)
        postfix = 1
        for i in range(len(nums) - 2, -1, -1):
            postfix = nums[i + 1] * postfix
            res[i] *= postfix
        return res

