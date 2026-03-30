class Solution:
    def isValid(self, s: str) -> bool:
        arr =[]
        map = {')':'(', '}':'{', ']':'['}
        for c in s:
            if c in map:
                if arr and map[c] == arr[-1]:
                    arr.pop()
                else:
                    return False
            else:
                arr.append(c)
        return True if not arr else False
