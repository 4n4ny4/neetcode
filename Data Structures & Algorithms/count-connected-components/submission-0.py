class Solution:
    """
    strat: run bfs on each n and add to a visited set
    - each new run that hasn't been visited yet, add one to count
    return count
    """
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # create adjacency list
        adj = defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        # run dfs
        def dfs(node):
            if node in visited:
                return False
            visited.add(node)
            for nei in adj[node]:
                dfs(nei)
            return True

        count = 0
        visited = set()
        for i in range(n):
            if i not in adj:
                count += 1
            else:
                if dfs(i):
                    count += 1
        return count

