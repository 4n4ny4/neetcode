class Solution:
    def isPalindrome(self, s, i, j):
        while i < j:
            if s[i] != s[j]:
                return False
            i, j = i + 1, j - 1
        return True
    def partition(self, s: str) -> List[List[str]]:
        """
        """
        partitions = []
        part = []
        def dfs(i):
            if i >= len(s):
                partitions.append(part.copy())
                return
            for j in range(i, len(s)):
                # parittion here
                if self.isPalindrome(s, i, j):
                    part.append(s[i:j+1])
                    dfs(j+1)
                    part.pop()
        dfs(0)
        return partitions
            
        