class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        - goal: return a bool value according to if edges make up a tree
        - trees: no cycles
        - given: a list of undirected edges
        """
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visiting = set()
        def dfs (node, parent):
            if node in visited:
                return True
            if node in visiting:
                return False
            visiting.add(node)
            for nei in adj[node]:
                print(node, nei)
                if nei != parent:
                    if not dfs(nei, node):
                        return False
            visiting.remove(node)
            visited.add(node)
            return True
        
        visited = set()
        if not dfs(0, None):
            return False
        if len(visited) != n:
            return False
        return True



