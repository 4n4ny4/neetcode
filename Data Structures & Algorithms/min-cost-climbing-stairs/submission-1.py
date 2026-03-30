class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        """
        brute force solution:
        - we always start at floor 0
        - 2 decisions: go up 1 floor, go up 2 floors

        2 variables:
        - start at 0 or 1st floor
        - take 1 or 2 steps
        __ __ __ 
        """
        if len(cost) == 2:
            return cost[0]
        cache = [0] * len(cost)
        cache[len(cost) - 1] = cost[len(cost) - 1]
        cache[len(cost) - 2] = cost[len(cost) - 2]

        for i in range(len(cost) - 3, -1, -1):
            cache[i] = min(cache[i+1] + cost[i], cache[i+2] + cost[i])
        return min(cache[0], cache[1])
