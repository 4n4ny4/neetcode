class Solution:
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
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        inedges = {}
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
            if u not in inedges:
                inedges[u] = 0
            if v not in inedges:
                inedges[v] = 0
            inedges[u] += 1
            inedges[v] += 1
        q = deque()
        for n in inedges:
            if inedges[n] == 1:
                q.append(n)
        while q:
            node = q.popleft()
            inedges[node] -= 1
            for nei in adj[node]:
                inedges[nei] -= 1
                if inedges[nei] == 1:
                    q.append(nei)
        for u, v in reversed(edges):
            if inedges[u] > 1 and inedges[v] > 1:
                return [u,v]



 
            