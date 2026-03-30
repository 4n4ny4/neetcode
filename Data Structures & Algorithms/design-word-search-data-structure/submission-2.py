class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.end = True

    def search(self, word: str) -> bool:
        def innerSearch(curr, index):
            if index == len(word) - 1:
                    if word[index] == '.':
                        return any(curr.children[c].end for c in curr.children)
                    return word[index] in curr.children and curr.children[word[index]].end
            if word[index] not in curr.children and word[index] != '.':
                return False
            if word[index] == '.':
                for char in curr.children:
                    next_node = curr.children[char]
                    value = innerSearch(next_node, index + 1)
                    if value:
                        return True
                return False
            else:
                curr = curr.children[word[index]]
                return innerSearch(curr, index + 1)
        return innerSearch(self.root, 0)

       
            
        
