class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        store max and min for each num
        """
        curMin, curMax = [1,1]
        res = - float('inf')
        for i in range(len(nums) - 1, -1, -1):
            tmp = min(curMin * nums[i], curMax * nums[i], nums[i])
            curMax = max(curMax * nums[i], curMin * nums[i], nums[i])
            curMin = tmp
            res = max(res, curMax)
        return res








        # def maxSub(i):
        #     num = nums[i]
        #     maxNum = nums[i]
        #     for j in range(i + 1, len(nums)):
        #         num*= nums[j]
        #         maxNum = max(maxNum, num)
        #     return maxNum


        # maxAmt = -float('inf')
        # for i in range(len(nums)):
        #     maxAmt = max(maxAmt, maxSub(i))
        # return maxAmt