class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {')': '(', ']': '[', '}': '{'}
        for char in s:
            if char == '(' or char == '[' or char == '{':
                stack.append(char)
            if char == ')' or char == ']' or char == '}':
                if stack:
                    top = stack.pop()
                    if d[char] != top:
                        return False
                else:
                    return False
        if stack:
            return False
        return True
