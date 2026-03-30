class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        """
        dp[i] = min cost painting from house i till end
        """
        dp = defaultdict(int)
        for i in range(len(costs) - 1, -1, -1):
            dp[(i, 0)] = min(costs[i][0] + dp[(i + 1, 1)], costs[i][0] + dp[(i + 1, 2)])
            dp[(i, 1)] = min(costs[i][1] + dp[(i + 1, 0)], costs[i][1] + dp[(i + 1, 2)])
            dp[(i, 2)] = min(costs[i][2] + dp[(i + 1, 1)], costs[i][2] + dp[(i + 1, 0)])
        return min(dp[(0, 0)], dp[(0, 1)], dp[(0, 2)])