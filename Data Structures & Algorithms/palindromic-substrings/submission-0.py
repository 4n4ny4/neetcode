class Solution:
    def countSubstrings(self, s: str) -> int:
        def helper(l, r):
            total = 0
            while l >= 0 and r < len(s) and s[l] == s[r]:
                total += 1
                l,r = l - 1, r + 1
            return total
        
        totalCount = 0
        for i in range(len(s)):
            oddCount = helper(i, i)
            evenCount = helper(i, i+1)
            totalCount += (oddCount + evenCount)
        return totalCount
