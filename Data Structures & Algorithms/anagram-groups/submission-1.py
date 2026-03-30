class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        strat: 
        - group anagrams together into sublists
        - create a dictionary of 26-length array as key and array of values
        - construct 26 length array for each word
        """
        dic = defaultdict(list)
        for word in strs:
            arr = [0 for i in range(26)]
            for char in word:
                idx = ord(char) - ord('a')
                arr[idx] += 1
            dic[tuple(arr)].append(word)
        
        res = []
        for group in dic.values():
            res.append(group)
        return res
