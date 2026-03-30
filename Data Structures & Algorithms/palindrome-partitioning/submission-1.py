class Solution:
    def partition(self, s: str) -> List[List[str]]:
        """
        start and end
        two choices:
        - cut at end and search for new palindrome sequence starting end + 1
        - don't cut and continue extending end 
        """
        res = []
        path = []
        def helper(i):
            def isPal(pal):
                l, r = 0, len(pal) - 1
                while l < r:
                    if pal[l] != pal[r]:
                        return False
                    l += 1
                    r -= 1
                return True
            
            if i == len(s):
                res.append(path.copy())
                return
            for j in range(i, len(s)):
                if isPal(s[i:j+1]):
                    path.append(s[i:j+1])
                    helper(j+1)
                    path.pop()
        helper(0)
        return res
            
        
                





