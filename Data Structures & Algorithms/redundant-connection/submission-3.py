class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        parents = [i for i in range(n)]
        rank = [0] * n
        def findParent(n):
            if parents[n] == n:
                return n
            else:
                n = findParent(parents[n])
            return n
        
        def union(n1, n2):
            p1, p2 = findParent(n1), findParent(n2)
            if p1 == p2:
                return False
            if rank[p1] < rank[p2]:
                parents[p1] = p2
                rank[p2] += rank[p1]
            else:
                parents[p2] = p1
                rank[p1] += rank[p2]
            return True
        

        for n1, n2 in edges:
            if not union(n1, n2):
                return [n1, n2]