
import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        """
        given: weighted directed graph and starting vertex
        - n = number of vertices
        - edges: [source, dest, weight]
        - src = source vertex

        goal: return the shortest distance from starting vertex to every other vertex

        note: if vertex is unreachable from source, its shortest path should be -1
        - use the while minheap bc conenctedness is not guaranteed
        """

        # build adjacency list
        graph = {i: [] for i in range(n)}
        for s, dest, weight in edges:
            graph[s].append((weight, dest))
        shortestPaths = {}
        minHeap = [[0, src]]
        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            if n1 in shortestPaths:
                continue
            shortestPaths[n1] = w1
            for w2, n2 in graph[n1]:
                if n2 not in shortestPaths:
                    heapq.heappush(minHeap, [w1 + w2, n2])
        for i in range(n):
            if i not in shortestPaths.keys():
                shortestPaths[i] = -1
        return shortestPaths
            
        
        





        