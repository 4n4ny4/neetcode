class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {')': '(', '}': '{', ']':'['}
        for char in s:
            stack.append(char)
            if stack[-1] in hashmap.keys():
                f = stack.pop()
                c = stack.pop() if stack else ""
                if hashmap[f] != c:
                    return False
        return len(stack) == 0


        