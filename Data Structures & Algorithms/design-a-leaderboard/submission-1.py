from sortedcontainers import SortedDict
class Leaderboard:

    def __init__(self):
        self.scores = {}
        self.sortedScores = SortedDict()

    def addScore(self, playerId: int, score: int) -> None:
        if playerId not in self.scores:
            self.scores[playerId] = -score
            self.sortedScores[-score] = self.sortedScores.get(-score, 0) + 1
        else:
            preScore = self.scores[playerId]
            val = self.sortedScores.get(preScore)
            if val == 1:
                del self.sortedScores[preScore]
            else:
                self.sortedScores[preScore] = val - 1
            newScore = preScore + -1 * score
            self.scores[playerId] = newScore
            self.sortedScores[newScore] = self.sortedScores.get(newScore, 0) + 1


    def top(self, K: int) -> int:
        count, total = 0, 0
        for score, num_players in self.sortedScores.items():
            for _ in range(num_players):
                total += -score
                count += 1

                if count == K:
                    return total
        return total

    def reset(self, playerId: int) -> None:
        pre_score = self.scores[playerId]
        self.scores[playerId] = 0
        if self.sortedScores[pre_score] == 1:
            del self.sortedScores[pre_score]
        else:
            self.sortedScores[pre_score] -= 1
        del self.scores[playerId]
        
        


# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)
