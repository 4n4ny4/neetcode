class Solution:
    """
    given: 2d character grid and a list of words
    sol: must return list of all words present in grid

    problem:
    - must be possible to form the word with a path h or v neighbor cell
    - same cell may NOT be used more than once in a word

    strat:
    let the matrix be like a trie where children are all neighboring. mark a letter once added to trie so not revisited
    - for each word in the list:
        - take the starting letter of that word
        - find all possible locations of that starting letter:
            - for each location, perform dfs to get all words that can be formed

            - marked = set() - gets reset with each new word
            dfs(r, c, index):
                if word[index] != board[r][c]:
                    return False
                marked.add((r,c))
                children = [[1,0], [0,1], [-1,0], [0,-1]]
                for dr, dc in children:
                    if r + dr not in marked and c + dc not in marked:
                        if dfs(r + dr, c + dc, index + 1):
                            return True
                return False


    """
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        marked = set()
        res = []
        def dfs(r, c, index, word):
            if index == len(word) - 1:
                if board[r][c] != word[index]:
                    return False
                else:
                    return True
            print((r,c))
            print(index)
            if word[index] != board[r][c]:
                return False
            marked.add((r,c))
            print("marked", marked)
            children = [[1,0], [0,1], [-1,0], [0,-1]]
            for dr, dc in children:
                if (r+dr, c+dc) not in marked and r + dr < len(board) and c + dc < len(board[0]) and min(r + dr,c+dc) >= 0:
                    if dfs(r + dr, c + dc, index + 1, word):
                        return True
            print("no viable next steps found")
            marked.remove((r,c))
            return False
        start = {word: [] for word in words}
        ROWS, COLS = len(board), len(board[0])
        for r in range(ROWS):
            for c in range(COLS):
                for word in words:
                    if board[r][c] == word[0]:
                        start[word].append((r,c))
        for word in words:
            for r, c in start[word]:
                marked.clear()
                if dfs(r, c, 0, word):
                    res.append(word)
                    break
        return res
# [["a","b","c"],
#  ["a","e","d"],
#. ["a","f","g"]]
#eaabcdgfa
        