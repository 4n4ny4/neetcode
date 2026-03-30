class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        """
        - n gas stations
        - cost[i] - amount of gas needed to travel from ith to i + 1th 

        """
        if sum(gas) < sum(cost):
            return -1
        startIdx = 0
        dist = 0
        tank = 0
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                startIdx = i + 1
                tank = 0
            else:
                dist += 1
        return startIdx



        
        
