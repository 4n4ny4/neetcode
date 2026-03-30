class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        """
        we need to somehow construct a graph from the words

        create adj list for words 
        """
        letters = set()
        for word in words:
            for l in word:
                letters.add(l)

        
        adj = defaultdict(list)
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]
            for j in range(len(w1)):
                if j >= len(w2):
                    return ""
                if w1[j] != w2[j]:
                    adj[w2[j]].append(w1[j]) # letter -> prereq
                    break
        print(adj)
        
        path = []
        visiting = set()
        visited = set()
        # then we run a postorder dfs
        def dfs(i):
            if i in visiting:
                return False
            if i in visited:
                return True
            visited.add(i)
            visiting.add(i)
            for nxt in adj[i]:
                if not dfs(nxt):
                    return False
            path.append(i)
            visiting.remove(i)
            return True

        
      
        for i in letters:
            if i not in visited:
                if not dfs(i):
                    return ""
        return "".join(path)
            