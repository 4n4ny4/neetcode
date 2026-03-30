class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()
        found = False
        def dfs(i, r, c, visited, found):
            if i == len(word):
                return True
            if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]) or (r,c) in visited:
                return False
            visited.add((r,c))
            if word[i] != board[r][c]:
                visited.remove((r,c))
                return False
            else:
                i += 1
            offset = [[0,1], [-1,0], [1,0], [0,-1]]
            for dr, dc in offset:
                if dfs(i, dr + r, dc + c, visited, found):
                    return True
            visited.remove((r,c))
            return False

            

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    found = dfs(0, r, c, visited, False) or found
        return found