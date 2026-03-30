class Solution:
    def isValid(self, s: str) -> bool:
        arr = []
        map = {'(': ')', '{': '}','[': ']'}
        for i in range(len(s)):
            if s[i] in map.keys():
                arr.append(s[i])
            else:
                if arr and map[arr[-1]] == s[i]:
                    arr.pop()
                else:
                    return False
        return len(arr) == 0