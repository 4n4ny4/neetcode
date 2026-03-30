from collections import defaultdict
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        """
        strat:
        1. given every consecutive pair of words in the list
            - find the first letter that differs between the two words
            - add to graph: firstword's letter -> 2nd word's letter
            - if there is no difference (words are same), then just order
                first word's letter -> 2nd word's letter
        2. topologically sort grpah and return result
        """
        graph = defaultdict(list) # letter: letters that come before 
        extraWords = set()
        def addToGraph(first, second):
            i, j = 0, 0
            firstDiffLetter = ""
            secondDiffLetter = ""
            while i < len(first) and j < len(second):
                if first[i] == second[j]:
                    j+=1
                    i+=1
                    continue
                if first[i] != second[j]:
                    firstDiffLetter = first[i]
                    secondDiffLetter = second[j]
                    break
            # "br", "bre" - no extra insight
            if not firstDiffLetter and not secondDiffLetter:
                if len(first) > len(second):
                    return False
                else:
                    return True
            graph[secondDiffLetter].append(firstDiffLetter)
            return True

        def topologicalSort(node, visited, path, topoOrder, graph):
            if node in path:
                return False
            if node in visited:
                return True
            visited.add(node)
            path.append(node)
            for nei in graph[node]:
                if not topologicalSort(nei, visited, path, topoOrder, graph):
                    return False
            topoOrder.append(node)
            path.pop()
            return True

        res = ""
        if len(words) == 1:
            res = ''.join(words)
        L, R = 0, 1
        while R != len(words):
            first = words[L]
            second = words[R]
            if not addToGraph(first, second):
                return res
            L += 1
            R += 1
        visited = set()
        path = []
        topoOrder = []
        for node in list(graph.keys()):
            if node not in visited:
                if not topologicalSort(node, visited, path, topoOrder, graph):
                    return ""
        
        for word in words:
            for l in word:
                if l not in topoOrder:
                    extraWords.add(l)
        res = "".join(topoOrder) + "".join(extraWords)
        return res
        
