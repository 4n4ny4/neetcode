class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lTor = []
        rTol = [0 for _ in range(len(nums))]
        product = 1
        for num in nums:
            lTor.append(product)
            product *= num
        product = 1
        for i in range(len(nums) - 1, -1, -1):
            rTol[i] = product
            product *= nums[i]
        res = []
        for j in range(len(nums)):
            res.append(rTol[j] * lTor[j])
        return res
