class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        bottom up sol:
        dp[i] represents wether we can reach the end starting at i
        """
    
        dp = defaultdict(bool)
        dp[len(nums) - 1] = True
        for i in range(len(nums) - 2, -1, -1):
            for j in range(nums[i]+1):
                if dp[i + j]:
                    dp[i] = True
                    break
        return dp[0]


