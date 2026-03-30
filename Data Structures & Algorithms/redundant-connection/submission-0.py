# class Solution:
#     """
#     given: 
#     - undirected graph with n nodes labeled 1 to n
#     - no cycles and n -1 edges
#     - add an edge that didn't exist before
#     - return the edge that can be removed so graph is non-cyclical 
#     - if mulitple answers, give edge that appears last in list

#     strat:
#     1. union find
#     - union find tree data structure to detect cycles
#     - reverse list and union edges listed
#     - if the union results in the same parent being detected, remove the edge

#     2. dfs
#     - create adjacency list of nodes in graph
#     - add node to set 
#     - if a node is revisited then we've found a cycle

#     """
#     def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
#         def dfs(u, parent):
#             if u in visiting:
#                 return True
#             visiting.add(u)
#             for nei in adj[u]:
#                 if nei == parent:
#                     continue
#                 if dfs(nei, u):
#                     return True
#             return False

#         adj = defaultdict(list)
#         visiting = set()

#         for u, v in reversed(edges):
#             adj[u].append(v)
#             adj[v].append(u)
#             visiting.clear()
#             if dfs(v, u):
#                 return [u,v]
#         return []

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        def dfs(u, target, visited):
            if u == target:
                return True
            visited.add(u)
            for nei in adj[u]:
                if nei not in visited:
                    if dfs(nei, target, visited):
                        return True
            return False

        adj = defaultdict(list)
        for u, v in edges:
            visited = set()
            if u in adj and v in adj and dfs(u, v, visited):
                return [u,v]
            adj[u].append(v)
            adj[v].append(u)
        return []
        
            