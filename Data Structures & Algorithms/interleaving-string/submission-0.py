class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        cache = {}
        def dfs (i, j):
            if (i, j) in cache:
                return cache[(i, j)]
            if i + j == len(s3):
                return i == len(s1) and j == len(s2)
            useS1 = i < len(s1) and (s3[i+j] == s1[i]) and dfs(i + 1, j)
            if useS1:
                cache[(i, j)] = True
                return True
            useS2 = j < len(s2) and (s3[i+j] == s2[j]) and dfs(i, j + 1)
            if useS2:
                cache[(i, j)] = True
                return True
            cache[(i, j)] = False
            return False
        return dfs(0, 0)
