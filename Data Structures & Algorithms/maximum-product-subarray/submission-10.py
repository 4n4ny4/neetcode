class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        """
        store max and min for each num
        """
        dp = [[float('inf'), -float('inf')] for _ in range(len(nums) + 1)] # min, max
        dp[len(nums)] = [1,1]
        for i in range(len(nums) - 1, -1, -1):
            dp[i][0] = min(dp[i+1][0] * nums[i], dp[i+1][1] * nums[i], nums[i])
            dp[i][1] = max(dp[i+1][0] * nums[i], dp[i+1][1] * nums[i], nums[i])
        print(dp)
        res = [dp[i][1] for i in range(len(dp) - 1)]
        return max(res)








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