class Solution:
    def numSquares(self, n: int) -> int:
        """
        dp[i] = least number of perfect square ints that sum up to i
        iterate over nums outside; iterate forwared (reuse same)

        dp[0] = 0
        dp[i] = min(dp[i - num] + 1, dp[i])
        """
        def getPerfectSquares(num):
            nums = []
            curr = 1
            while curr * curr <= num:
                nums.append(curr * curr)
                curr += 1
            return nums

        nums = getPerfectSquares(n)
        print(nums)

        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        for num in nums:
            for i in range(n + 1):
                dp[i] = min(dp[i - num] + 1, dp[i])
        return dp[n]


        dp = [float('inf')] * (n + 1)
        


        