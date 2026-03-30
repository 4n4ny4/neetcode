class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr_str = ""
        num = 0
        for c in s:
            if c.isdigit():
                num = num * 10 + int(c)
            elif c == '[':
                stack.append((curr_str, num))
                curr_str = ""
                num = 0
            elif c == ']':
                prev_str, repeat = stack.pop()
                curr_str = prev_str + curr_str * repeat
            else:
                curr_str += c
        return curr_str





