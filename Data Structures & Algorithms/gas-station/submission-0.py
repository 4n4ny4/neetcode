class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        """
        - n gas stations
        - cost[i] - amount of gas needed to travel from ith to i + 1th 

        """
        cache = {}
        def dfs(i, distance, tank):
            if tank < 0:
                return False
            if distance == len(gas):
                return True
            if (i, distance, tank) in cache:
                return cache[i, distance, tank]
            if dfs((i+1)% len(gas), distance + 1, tank + gas[i] - cost[i]):
                cache[(i, distance, tank)] = True
                return True
            cache[(i, distance, tank)] = False
            return cache[(i, distance, tank)]

        for i in range(len(gas)):
            if dfs(i, 0, 0):
                return i
        return -1
