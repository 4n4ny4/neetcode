class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {']': '[', '}': '{', ')':'('}
        for n in s:
            if n in map.values():
                stack.append(n)
            elif n in map.keys():
                if not stack:
                    return False
                val = stack.pop()
                if not map[n] == val:
                    return False
        return stack == []
