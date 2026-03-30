from collections import defaultdict
from typing import List

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        """
        A tree is acyclic and connected. Check for both using DFS.
        """
        if n == 1:  # Edge case: a single node is trivially a valid tree.
            if edges == []:
                return True
            return False
        
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        
        def dfs(node, prev):
            if node in visited:
                return False  # Cycle detected.
            visited.add(node)
            for nei in adj[node]:
                if nei != prev:  # Avoid going back to the parent.
                    if not dfs(nei, node):
                        return False
            return True
        
        # Start DFS from node 0
        if not dfs(0, -1):
            return False
        
        # Check if all nodes were visited (the graph is connected)
        return len(visited) == n

        

        