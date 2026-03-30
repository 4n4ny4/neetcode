class Solution:
    """
    k = start node
    goal: return the min time it takes for all n nodes to recieve a signal
    if its impossible, return - 1

    strat:
    - dijkstras algo 
    - a list of shortest paths to all nodes
    - return the max in that list
    """
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # creating adj list
        adj = defaultdict(list)
        for src, dest, time in times:
            adj[src].append((time, dest))
        heap = []
        shortestPaths = {}
        heapq.heappush(heap, (0,k))
        while heap:
            print(heap)
            weight, node = heapq.heappop(heap)
            for w, nei in adj[node]:
                if nei not in shortestPaths.keys():
                    heapq.heappush(heap, (weight + w, nei))
            if node not in shortestPaths:
                shortestPaths[node] = weight
        
        if len(shortestPaths) != n:
            return -1
        else:
            return max(shortestPaths.values())
            
        
