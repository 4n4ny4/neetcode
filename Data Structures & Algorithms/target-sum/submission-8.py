class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        """
        - dp from 0 to target
        dp[0] = 1

        dp[i] = total num ways to sum up to i

        dp[i] = dp[i - num] + dp[i + num] # can be added or subtracted
        can use each num once -> need to traverse backward

        P + N = target
        P - N = sum

        2P = target + sum

        P = (target + sum) //2
        """
        if abs(target) > sum(nums):
            return 0
        dp = defaultdict(int)
        dp[0] = 1
        if (target + sum(nums)) % 2:
            return 0
        P = (target + sum(nums)) // 2

        for num in nums:
            for i in range(P, -1, -1):
                dp[i] += dp[i - num]
        return dp[P]



