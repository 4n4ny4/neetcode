class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        """
        weighted graph where a -> b has a weight of 4.0 
        b -> c has weight 1
        ab -> bc has weight 3.25

        for ai, bi in equations:
            adj[ai] = (values[i], bi)
            adj[bi] = (1/values[i], ai)
        if there's no path, we return -1
        to get a,c we do dfs starting from a till we get to c and multiply the weights
        b to a 
        """

        def dfs(start, end, res, visited):
            if start == end:
                return res
            visited.add(start)
            for nei, w in adj[start]:
                if nei not in visited:
                    val = dfs(nei, end, res * w, visited)
                    if val != -1.0:
                        return val
            return -1.0
                


            
        adj = defaultdict(list)
        for i in range(len(equations)):
            n1, n2 = equations[i]
            adj[n1].append((n2, values[i]))
            adj[n2].append((n1, 1/values[i]))
        res = []
        print(adj)
        for v1, v2 in queries:
            if v1 not in adj or v2 not in adj:
                res.append(-1.0)
            else:
                res.append(dfs(v1, v2, 1, set()))
        return res

        
