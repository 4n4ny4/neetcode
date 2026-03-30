class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            length = len(word)
            res += str(length)
            res += "#"
            res += word
        return res

    def decode(self, s: str) -> List[str]:
        print(s)
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            num = s[i:j]
            print(num)
            num = int(num)
            i = j + 1
            res.append(s[i:i + num])
            i = i + num
            print(res)
        return res

