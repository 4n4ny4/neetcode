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
        level = 1
        clones[node] = Node(node.val)

        def bfs(node):
            q = deque()
            q.append(node)
            while q:
                curr = q.popleft()
                for neighbor in curr.neighbors:
                    if neighbor not in clones:
                        clones[neighbor] = Node(neighbor.val)
                        q.append(neighbor)
                    clones[curr].neighbors.append(clones[neighbor])
        bfs(node)
        return clones[node]