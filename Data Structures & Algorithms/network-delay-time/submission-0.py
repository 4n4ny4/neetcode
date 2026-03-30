import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        """
        directed nodes: 1 -n
        times: a list of edges
            - ui, vi, ti
        k: node that will send signal

        strat:
        - dijkstra's algo
        - take max of the array return that value
        """
        # construct graph
        graph = {}
        for i in range(1, n+1):
            graph[i] = []
        for n1, n2, w in times:
            graph[n1].append((w, n2))
        minHeap = [[0, k]]
        shortest = {i: -1 for i in range(1,n+1)}
        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            if shortest[n1] != -1:
                continue
            for w2, n2 in graph[n1]:
                if shortest[n2] == -1:
                    heapq.heappush(minHeap, (w1+w2, n2))
            shortest[n1] = w1
        for node in shortest:
            if shortest[node] == -1:
                return -1
        return max(shortest.values())



