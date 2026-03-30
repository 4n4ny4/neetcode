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
        nodes = {i:[] for i in range(n)}
        for s, d, w in edges:
            nodes[s].append((w, d))
        minHeap = [[0, src]]
        costs = {}
        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            if n1 in costs:
                continue
            costs[n1] = w1
            for w2, n2 in nodes[n1]:
                if n2 not in costs:
                    heapq.heappush(minHeap, (w2 + w1, n2))
        for n in nodes:
            if n not in costs:
                costs[n] = -1
        
        return costs






        