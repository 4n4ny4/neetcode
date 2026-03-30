class Solution:
    def isValid(self, s: str) -> bool:
        arr = []
        mapping = {'(':')', '[':']', '{': '}'}
        for c in s:
            if c in mapping.keys():
                arr.append(c)
            elif arr and mapping[arr[-1]]==c:
                arr.pop()
            else:
                return False
        return len(arr) == 0
                
        