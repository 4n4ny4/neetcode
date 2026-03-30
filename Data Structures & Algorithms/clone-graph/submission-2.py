"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        clones = {}

        def dfs(node):
            if node in clones:
                return clones[node]
            copy = Node(node.val)
            clones[node] = copy
            for neighbor in node.neighbors:
                clones[node].neighbors.append(dfs(neighbor))
            return clones[node]

        dfs(node)
        


        dfs(node)
        return clones[node]