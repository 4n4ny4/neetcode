class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        """
        goal: return cheapest price from src to dest iwth at most k stops or -1 if impossible
        """
        adj = defaultdict(list)
        for u, v, price in flights:
            adj[u].append((price, v))
        h = []
        heapq.heappush(h, (0, src, 0))
        minPrice = float('inf')
        while h:
            price, curr, stops = heapq.heappop(h)
            if curr == dst and stops <= k + 1:
                minPrice = min(price, minPrice)
            for p, nei in adj[curr]:
                if stops + 1 <= k + 1:
                    heapq.heappush(h, (price + p, nei, stops + 1))
        return -1 if minPrice == float('inf') else minPrice



