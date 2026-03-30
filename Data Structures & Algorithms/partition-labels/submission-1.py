class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        """
        - make a defaultdict of all chars in s and their indices
        - pick the first char check what it goes till
            - iterate through there and for every char decide on teh maxlength
            - cur then make i that + 1
        """
        charToIndex = defaultdict(int)
        s = list(s)
        for i, c in enumerate(s):
            charToIndex[c] = max(charToIndex[c], i)
        res = []
        i = 0
        while i < len(s):
            char = s[i]
            lastIdx = charToIndex[char]
            newLastIdx = lastIdx
            j = i
            while j < newLastIdx:
                newLastIdx = max(newLastIdx, charToIndex[s[j]])
                j += 1
            print(newLastIdx, i)
            res.append(newLastIdx - i + 1)
            i = newLastIdx + 1
        return res

