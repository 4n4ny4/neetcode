class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        free = []
        for i, c in enumerate(s):
            if c == '(':
                stack.append(i)
            if c == '*':
                free.append(i)
            if c == ')':
                if not stack:
                    if not free:
                        return False
                    else:
                        free.pop()
                else:
                    stack.pop()
        i, j = 0, 0
        while i < len(stack) and j < len(free):
            if free[j] > stack[i]:
                j += 1
                i += 1
            else:
                j += 1
        if i == len(stack):
            return True
        if j == len(free):
            return False




                