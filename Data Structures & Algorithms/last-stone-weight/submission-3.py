class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [s * -1 for s in stones]
        heapq.heapify(stones)
        while len(stones) >= 2:
            s1, s2 = heapq.heappop(stones), heapq.heappop(stones)
            if (s1*-1) > (s2*-1):
                heapq.heappush(stones, s1 - s2)
            elif (s1*-1) < (s2*-1):
                heapq.heappush(stones, s2 - s1)
        return stones[0] * -1 if stones else 0
