class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        target = sum(stones) // 2
        dp = defaultdict(bool)
        dp[0] = True
        for stone in stones:
            for i in range(target, -1, -1):
                dp[i] = dp[i] or dp[i-stone]
        for i in range(target, -1, -1):
            if dp[i]:
                return sum(stones) - (2 * i)