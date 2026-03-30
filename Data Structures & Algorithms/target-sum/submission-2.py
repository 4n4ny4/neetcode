class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int)
        dp[0] = 1 # target, count
        for num in nums:
            nxt = defaultdict(int)
            for t, count in dp.items():
                nxt[t - num] += count
                nxt[t + num] += count
            dp = nxt
        return dp[target]