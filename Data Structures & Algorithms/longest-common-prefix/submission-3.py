class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        else:
            firstword = strs[0]
            j = 0
            maxLength = len(firstword)

            for i in range(1, len(strs)):
                count = 0
                while j < len(strs[i]) and j < len(firstword):
                    word = strs[i]
                    if word[j] == firstword[j]:
                        count += 1
                        j += 1
                    else:
                        break
                print(maxLength)
                maxLength = min(maxLength, count)
                j = 0
            
            return firstword[:maxLength]

