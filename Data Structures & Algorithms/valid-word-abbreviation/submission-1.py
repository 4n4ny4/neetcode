class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        """
        loop through the abbreviation:
            - if its alpha .isalpha() check that it matches corresponding index in word
            - if isdigit, get the whole digit
                - if it starts with a zero, its not valid
                - check if the curr index + num is within bounds
                - continue from that index
        """
        i, j = 0, 0
        while i < len(abbr) and j < len(word):
            print(i, j)
            if abbr[i].isalpha():
                if word[j] != abbr[i]:
                    return False
                i += 1
                j += 1
            elif abbr[i].isdigit():
                number = ""
                while i < len(abbr) and abbr[i].isdigit():
                    number += abbr[i]
                    i += 1
                breadth = int(number)
                print("breadth", breadth)
                if j + breadth - 1 >= len(word) or number[0] == '0':
                    return False
                j = j + breadth 
                print("digit", i, j)
        if j != len(word) or i != len(abbr):
            return False
        return True
            
                
