class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        """
        nums: array
        target: int

        """
        dp = defaultdict(int)
        dp[0] = 1
        for n in nums:
            new_dp = defaultdict(int)
            for tar, count in dp.items():
                new_dp[n+tar] += count
                new_dp[tar-n] += count
            dp = new_dp
        return dp[target]



            
