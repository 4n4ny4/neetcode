class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res += str(len(word))
            res += "#"
            res += word
        print(res)
        return res
    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        while i < len(s):
            num = ""
            while s[i] != '#':
                num += s[i]
                i += 1
            res = ""
            num = int(num)
            endpos = i + num
            i += 1
            while i <= endpos:
                res += s[i]
                i += 1
            ans.append(res) 
        return ans

