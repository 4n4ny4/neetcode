class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()

        adj = defaultdict(list)
        
        for par, chile in edges:
            adj[par].append(chile)
            adj[chile].append(par)

        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for nxt in adj[node]:
                dfs(nxt)
        
        count = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
            if len(visited) == n:
                return count
        return 0
