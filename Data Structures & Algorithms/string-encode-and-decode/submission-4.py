class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in range(len(strs)):
            add = str(len(strs[i])) + '#' + strs[i]
            s += add
        print(s)
        return s

    def decode(self, s: str) -> List[str]:
        res, i= [], 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            size = int(s[i:j])
            word = s[j + 1: j + 1 + size]
            res.append(word)
            i = j + 1 + size
        return res

