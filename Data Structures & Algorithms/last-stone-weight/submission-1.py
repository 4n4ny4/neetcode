
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        self.stones = stones
        self.newStones = list(map(lambda stone: -1 * stone, self.stones))
        heapq.heapify(self.newStones)
        while (len(self.newStones)) > 1:
            firstStone = (heapq.heappop(self.newStones)) * -1
            secStone = (heapq.heappop(self.newStones)) * -1
            print(firstStone, secStone)
            if firstStone < secStone:
                secStone -= firstStone
                heapq.heappush(self.newStones, secStone * -1)
            elif firstStone > secStone:
                firstStone -= secStone
                heapq.heappush(self.newStones, firstStone * -1)
        if len(self.newStones) > 0:
            return -1 * self.newStones[0]
        else:
            return 0