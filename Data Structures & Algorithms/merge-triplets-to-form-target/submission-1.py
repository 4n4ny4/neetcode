class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        """
        if any one of the elems is greater than corresponding pos in target --> false
        t
        """
        cache = {}
        def dfs(i):
            if triplets[i] == target:
                return True
            if triplets[i][0] > target[0] or triplets[i][1] > target[1] or triplets[i][2] > target[2]:
                return False
            if i in cache:
                return cache[i]
            for j in range(i+1, len(triplets)):
                og = triplets[j].copy()
                triplets[j] = [max(triplets[i][0],triplets[j][0]), max(triplets[i][1], triplets[j][1]), max(triplets[i][2],triplets[j][2])]
                if dfs(j):
                    cache[i] = True
                    return True
                triplets[j] = og
            cache[i] = False
            return False
        for i in range(len(triplets)):
            if dfs(i):
                return True
        return False
                
