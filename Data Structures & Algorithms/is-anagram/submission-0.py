class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdict = {}
        tdict = {}
        for c in s:
            if c not in sdict:
                sdict[c] = 0
            sdict[c] += 1
        for c in t:
            if c not in tdict:
                tdict[c] = 0
            tdict[c] += 1
        print(tdict)
        print(sdict)
        if len(tdict.keys()) != len(sdict.keys()):
            return False
        for char in sdict:
            if char not in tdict or sdict[char] != tdict[char]:
                return False
        return True
