class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        dp = defaultdict(bool)
        dp[0] = True #is it possible to sum up to i in dp[i] given numbers
        target = sum(stones) // 2
        for s in stones:
            for i in range(target + 1, -1, -1):
                dp[i] = dp[i] or dp[i-s]

        for i in range(target, -1, -1):
            if dp[i]:
                print(i, target)
                return abs(i - (sum(stones) - i))
        return 0