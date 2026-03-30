class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        if sum(matchsticks) % 4:
            return False
        side = sum(matchsticks) // 4
        sides = [side, side, side, side]
        matchsticks.sort(reverse=True)

        def dfs(i):
            if i == len(matchsticks):
                if 0 == sides[0] == sides[1] == sides[2] == sides[3]:
                    return True
                return False
            for j in range(len(sides)):
                if sides[j] < matchsticks[i]:
                    continue
                sides[j] -= matchsticks[i]
                if dfs(i + 1):
                    return True
                sides[j] += matchsticks[i]
            return False
             
        return dfs(0)

                
                
                



