from collections import defaultdict
import heapq
class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        visited = set()
        mst = 0
        for src, dest, weight in edges:
            adj[src].append((weight, dest))
            adj[dest].append((weight, src))
        minHeap = []
        for weight, nei in adj[0]:
            heapq.heappush(minHeap, [weight, 0, nei])
        visited.add(0)


        while minHeap:
            weight, src, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            mst+= weight
            for neiWeight, dest in adj[node]:
                if dest not in visited:
                    heapq.heappush(minHeap, [neiWeight, node, dest])
            visited.add(node)
        if len(visited) == n:
            return mst
        else:
            return -1



