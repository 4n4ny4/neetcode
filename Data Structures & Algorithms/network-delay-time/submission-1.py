class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # construct adj list
        # list of shortest times to get to that node (set everything to infinity)
        # explore all children of source node and pick the smallest weight one
        
        adj = {i:[] for i in range(1, n+1)}
        for u, v, t in times:
            adj[u].append((t,v))
        
        shortestDistances = {i: float('inf') for i in range(1, n+1)}
        shortestDistances[k] = 0
        minHeap = [(0, k)]
        while minHeap:
            currweight, currnode = heapq.heappop(minHeap)
            if shortestDistances[currnode] != float('inf') and currnode != k:
                continue
            shortestDistances[currnode] = currweight
            for neiweight, nei in adj[currnode]:
                if shortestDistances[nei] == float('inf'):
                    heapq.heappush(minHeap, (currweight + neiweight, nei))
        print(shortestDistances)
        maxDistance = max(shortestDistances.values()) 
        print(maxDistance)
        return -1 if maxDistance == float('inf') else maxDistance
