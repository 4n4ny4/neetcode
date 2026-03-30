class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        """
        construct dp from 0 to target adn set dp[0] = True
        for each index in dp:
            for n in nums:
                if n <= i:
                    dp[i] = dp[i] or dp[i - n]
        """
        if sum(nums) % 2:
            return False
        target = sum(nums) // 2

        dp = defaultdict(bool)
        dp[0] = True
        for n in nums:
            for i in range(target, n-1, -1):
                dp[i] = dp[i] or dp[i - n]
        return dp[target]
