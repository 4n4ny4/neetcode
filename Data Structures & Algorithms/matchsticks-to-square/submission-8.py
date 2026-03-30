class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        """
        matchsticks[i] = length of the ith matchstick
        goal: use all matchsticks to make one square
        - shouldn't beak any stick but can line them up 
        - each stick used once
        """
        target = sum(matchsticks) // 4
        res = []
        dp = {}
        def dfs(i, first, second, third, fourth):
            if i == len(matchsticks):
                if first == target and second == target and third == target and fourth == target:
                    return True
                else:
                    return False
            if (i, first, second, third, fourth) in dp:
                return dp[(i, first, second, third, fourth)]
            if first > target or second > target or third > target or fourth > target:
                return False
            opt1 = dfs(i + 1, first + matchsticks[i], second, third, fourth)
            opt2 = dfs(i + 1, first, second + matchsticks[i], third, fourth)
            opt3 = dfs(i + 1, first, second, third + matchsticks[i], fourth)
            opt4 = dfs(i + 1, first, second, third, fourth + matchsticks[i])

            if opt1 or opt2 or opt3 or opt4:
                return True
            dp[(i, first, second, third, fourth)] = False
            return dp[(i, first, second, third, fourth)]
        return dfs(0, 0, 0, 0, 0)
            
