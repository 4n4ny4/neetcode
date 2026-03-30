class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """
        i = pointer for word1, j = pointer for word2
        if word1[i] == word2[j]:
            continue
        else:
            replace or delete: 1 + dfs(i + 1, j + 1)
            insert: 1 + dfs(i, j + 1)
5
            monkey
            monkeys
        """
        dp = {}
        def dfs(i, j):
            if (i, j) in dp:
                dp[(i, j)]
            if i >= len(word1):
                return abs(len(word2) - j)
            if j >= len(word2):
                return abs(len(word1) - i) 
            if word1[i] == word2[j]:
                dp[(i, j)] = dfs(i + 1, j + 1)
                return dp[(i, j)]
            else:
                dp[(i, j)] = min(1 + dfs(i + 1, j + 1), 1 + dfs(i, j + 1), 1 + dfs(i + 1, j))
                return dp[(i, j)]
        return dfs(0, 0)