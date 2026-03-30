class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        """
        strat:
        1. build adjacency list
        2. for each node in the adjacency list
            run dfs on the node
        reverse the topological ordering
        """
        def dfs(node, adj, topoSort, path, visited):
            if node in path:
                return False
            if node in visited:
                return True
            path.append(node)
            visited.add(node)
            for neighbor in adj[node]:
                if not dfs(neighbor, adj, topoSort, path, visited):
                    # mistake: don't return dfs() recursive call bc
                    # it will return immediately after callling 1st
                    # elem. Instead check if the prev call returned False
                    # and if it did then return False
                    return False
            topoSort.append(node)
            path.pop()
            return True

        adj = {}
        for i in range(0, n):
            adj[i] = []
        for src, dest in edges:
            adj[src].append(dest)
        topoSort = []
        visited = set()
        path = []
        for node in adj:
            if not dfs(node, adj, topoSort, path, visited):
                return []
        print(topoSort)
        topoSort.reverse()
        return topoSort

        
            
        

