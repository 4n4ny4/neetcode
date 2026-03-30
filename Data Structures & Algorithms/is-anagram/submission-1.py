class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}
        hashmap2 = {}
        for char in s:
            hashmap[char] = hashmap.get(char, 0) + 1
        for char in t:
            hashmap2[char] = hashmap2.get(char, 0) + 1
        
        # checking if the hashmaps are the same
        if len(hashmap) != len(hashmap2):
            return False
        for n in hashmap:
            if n not in hashmap2:
                return False
            elif hashmap[n] != hashmap2[n]:
                return False
        return True