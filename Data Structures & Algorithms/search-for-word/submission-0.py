class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(r, c, i, visited):
            print((r,c))
            if i == len(word):
                return True
            visited.add((r,c))
            neighbors = [[0,1], [1,0], [-1,0], [0,-1]]
            for dr, dc in neighbors:
                row, col = r + dr, c + dc
                if min(row, col) < 0 or row >= len(board) or col >= len(board[0]) or (row, col) in visited:
                    continue
                if board[row][col] == word[i]:
                    if dfs(row, col, i + 1, visited):
                        return True
            visited.remove((r,c))
            return False


        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == word[0]:
                    visited = set()
                    if dfs(i, j, 1, visited):
                        return True
        return False