"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


plan:
- deep copy meaning we have to create new nodes and connect them
- given current node and its neighbors
- start with the current node and create a copy of this node
- traverse through all its neighbors - add to the neighbors list of this curr node
and then recursively call func with neighbor as input node (dfs)
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return node

        hashmap = {}
        def dfs(node):
            # adding node to hashmap if not already added
            if node in hashmap:
                return hashmap[node]
            # adding neighbors
            hashmap[node] = Node(node.val)
            for neighbor in node.neighbors:
                hashmap[node].neighbors.append(dfs(neighbor))
            return hashmap[node]
        return dfs(node) 






