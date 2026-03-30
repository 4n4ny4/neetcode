class Solution:
    def jump(self, nums: List[int]) -> int:
        """
        return min number of jumps to reach last pos
        dp[i] = min moves to land at end of array
        """
        dp = defaultdict(int)
        for i in range(len(nums) - 2, -1, -1):
            res = float('inf')
            for j in range(1, nums[i]+1):
                res = min(res, 1 + dp[j+i])
            dp[i] = res
        print(dp)
        return dp[0]












        # cache = {}
        # def helper(i, moves):
        #     if i >= len(nums):
        #         return float('inf')
        #     if i == len(nums) - 1:
        #         return moves
        #     if (i, moves) in cache:
        #         return cache[(i, moves)]
        #     cache[(i,moves)] = float('inf')
        #     for j in range(1, nums[i]+1):
        #         cache[(i, moves)] = min(cache[(i, moves)], helper(i + j, moves + 1))
        #     return cache[(i, moves)]

        # result= helper(0, 0)
        # return result
                   
