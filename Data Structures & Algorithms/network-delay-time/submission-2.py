class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        minHeap = [(0, k)]
        smallestDistances = {i: float('inf') for i in range(1, n+1)}
        for u, v, t in times:
            adj[u].append((t,v))
        while minHeap:
            print(minHeap)
            weight, node = heapq.heappop(minHeap)
            if smallestDistances[node] != float('inf'):
                continue
            smallestDistances[node] = weight
            for neiweight, nei in adj[node]:
                if smallestDistances[nei] != float('inf'):
                    continue
                heapq.heappush(minHeap, (neiweight + weight, nei))
        smallestDistance = max(smallestDistances.values())
        print(smallestDistances)
        return -1 if smallestDistance == float('inf') else smallestDistance





