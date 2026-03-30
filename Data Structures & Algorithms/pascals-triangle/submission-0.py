class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        """
        at each level: 
        - index - 1 nums in the middle
        - 1s always at the ends
        """
        if numRows == 1:
            return [[1]]
        elif numRows == 2:
            return [[1], [1,1]]
        else:
            res = [[1], [1,1]]
            rows = numRows - 2
            while rows > 0:
                cur = []
                prev = res[-1]
                print(prev)
                cur.append(1)
                i, j = 0, 1
                while i < len(prev) and j < len(prev):
                    cur.append(prev[i] + prev[j])
                    i += 1
                    j += 1
                cur.append(1)
                res.append(cur)
                rows -= 1
        return res

