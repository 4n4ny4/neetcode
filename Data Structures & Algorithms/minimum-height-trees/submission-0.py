class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        """
        height = bfs algo
        create adj list using edges
        perform bfs with root on every node from 0 to n -1
        return min height
        """
        def bfs(root, visited):
            q = deque()
            q.append(root)
            height = 0
            while q:
                for _ in range(len(q)):
                    node = q.popleft()
                    visited.add(node)
                    for nei in adj[node]:
                        if nei not in visited:
                            q.append(nei)
                height += 1
            return height
        
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

    
        heights = {}
        for i in range(n):
            h = bfs(i, set())
            if h not in heights:
                heights[h] = []
            heights[h].append(i)
        minHeight = min(heights.keys())
        return heights[minHeight]