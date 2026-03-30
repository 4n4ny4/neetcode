class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        flightPrices = [float('inf')] * n
        flightPrices[src] = 0
        tmp = flightPrices.copy()
        for i in range(k + 1):
            for s, d, p in flights:
                if flightPrices[s] == float('inf'):
                    continue
                if flightPrices[s] + p < tmp[d]:
                    tmp[d] = flightPrices[s] + p
            flightPrices = tmp.copy()
        return -1 if flightPrices[dst] == float('inf') else flightPrices[dst]
