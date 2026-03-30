class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        def dfs(i, visited):
            if i in visited:
                return 
            visited.add(i)
            res = 0
            for nei in adj[i]:
                if nei not in visited:
                    dfs(nei, visited)
        
        count = 0
        visited = set()
        for i in range(n):
            if i not in visited:
                dfs(i, visited)
                count += 1
        return count

