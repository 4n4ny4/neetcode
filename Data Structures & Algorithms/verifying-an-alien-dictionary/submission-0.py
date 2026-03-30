class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        """
        - strat: we can use the indexof the letter as a point system
        - build an array of points of length n words. if the array is not
        cases:
            - 
        """
        dic = {}
        for idx, letter in enumerate(order):
            dic[letter] = idx

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]
            for j in range(len(w1)):
                if j >= len(w2):
                    return False
                elif dic[w1[j]] < dic[w2[j]]:
                    break
                elif dic[w1[j]] > dic[w2[j]]:
                    return False 
        return True

                



