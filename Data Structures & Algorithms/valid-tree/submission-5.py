class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        a tree is acyclical - check for cycles using dfs
        """
        adj = defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        def dfs(n, prev, visited):
            if n in visited:
                return False
            visited.add(n)
            for nei in adj[n]:
                if nei != prev:
                    if not dfs(nei, n, visited):
                        return False
            return True
        visited = set()
        if not dfs(0,-1, visited):
            return False
        return len(visited) == n
        