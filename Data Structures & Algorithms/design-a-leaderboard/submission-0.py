class Leaderboard:

    def __init__(self):
        self.heap = []
        self.leaderboard = defaultdict(int)
        

    def addScore(self, playerId: int, score: int) -> None:
        self.leaderboard[playerId] += score
        heapq.heappush(self.heap, (-self.leaderboard[playerId], playerId))
        

    def top(self, K: int) -> int:
        buffer = []
        res = 0
        while self.heap and len(buffer) != K:
            score, id = heapq.heappop(self.heap)
            score *= -1
            if score == self.leaderboard[id]:
                res += score
                buffer.append((-score, id))
        for (score, id) in buffer:
            heapq.heappush(self.heap, (score, id))
        return res
        
    def reset(self, playerId: int) -> None:
        self.leaderboard[playerId] = 0
        heapq.heappush(self.heap, (0, playerId))
        


# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)
