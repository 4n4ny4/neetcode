class Solution:
    def partition(self, s: str) -> List[List[str]]:
        """
        keep s, e pointers

        """
        def isPalindrome(st, e):
            while st <= e:
                if s[st] != s[e]:
                    return False
                st, e = st + 1, e-1
            return True
        
        res = []
        def dfs(st, e, curr):
            if e == len(s) and st == len(s):
                res.append(curr.copy())
                return 
            if e == len(s):
                return
            if isPalindrome(st, e):
                curr.append(s[st:e+1])
                dfs(e+1, e+1, curr)
                curr.pop()
            dfs(st, e+1, curr)
        dfs(0,0, [])
        return res
            
