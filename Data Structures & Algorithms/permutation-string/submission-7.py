class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        s1arr = [0] *26
        s2arr = [0]*26
        k = len(s1)
        l,r = 0, k
        matches = 26

        for c in s1:
            s1arr[ord(c) - ord('a')] += 1
        for i in range(k):
            s2arr[ord(s2[i]) - ord('a')] += 1
        for i in range(len(s1arr)):
            if s1arr[i] != s2arr[i]:
                matches -= 1
        print(matches)
        
        while r < len(s2):
            if r - l + 1 <= k:
                char = s2[r]
                if s2arr[ord(char) - ord('a')] == s1arr[ord(char) - ord('a')]:
                    matches -= 1
                s2arr[ord(char) - ord('a')] += 1
                if s2arr[ord(char) - ord('a')] == s1arr[ord(char) - ord('a')]:
                    matches += 1
                r += 1
            elif matches == 26:
                return True
            else:
                oldchar = s2[l]
                if s2arr[ord(oldchar) - ord('a')] == s1arr[ord(oldchar) - ord('a')]:
                    matches -= 1
                l += 1
                if s2arr[ord(oldchar) - ord('a')]:
                    s2arr[ord(oldchar) - ord('a')] -= 1
                if s2arr[ord(oldchar) - ord('a')] == s1arr[ord(oldchar) - ord('a')]:
                    matches += 1
            
        return matches == 26

