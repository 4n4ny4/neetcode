class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupAnagrams = defaultdict(list)
        for s in strs:
            anagram = [0] * 26
            for c in s:
                anagram[ord(c) - ord('a')] += 1
            anagram = tuple(anagram)
            groupAnagrams[anagram].append(s)
        res = []
        for _, group in groupAnagrams.items():
            res.append(group)
        return res
