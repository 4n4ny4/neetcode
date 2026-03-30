class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1arr = [0] *26
        s2arr = [0]*26
        for c in s1:
            s1arr[ord(c) - ord('a')] += 1
        l,r = 0, 0
        k = len(s1)
        while r < len(s2):
            if r - l + 1 <= k:
                char = s2[r]
                s2arr[ord(char) - ord('a')] += 1
                r += 1
            elif s1arr == s2arr:
                return True
            else:
                oldchar = s2[l]
                l += 1
                if s2arr[ord(oldchar) - ord('a')]:
                    s2arr[ord(oldchar) - ord('a')] -= 1
            
        return s1arr == s2arr

