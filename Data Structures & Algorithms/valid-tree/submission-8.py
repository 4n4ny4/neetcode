class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)
        visited = set()
        for par, child in edges:
            adj[par].append(child)
            adj[child].append(par)

        def dfs(node, parent):
            if node in visited:
                return False

            visited.add(node)
            for child in adj[node]:
                if child != parent:
                    if not dfs(child, node):
                        return False
            return True
        if not dfs(0, -1):
            return False
        return len(visited) == n
