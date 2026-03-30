class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.rank = [0] * (n)
    
    def findParent(self, n):
        if self.parents[n] == n:
            return n
        else:
            n = self.findParent(self.parents[n])
        return n
    

    def union(self, n1, n2):
        p1, p2 = self.findParent(n1), self.findParent(n2)
        if p1 == p2:
            return False
        if self.rank[p1] < self.rank[p2]:
            self.rank[p2] += self.rank[p1]
            self.parents[p1] = p2
        else:
            self.rank[p1] += self.rank[p2]
            self.parents[p2] = p1
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        emailsToAcct = {}
        for i, a in enumerate(accounts):
            for email in a[1:]:
                if email in emailsToAcct:
                    uf.union(emailsToAcct[email], i) # merging accounts with the same email
                else:
                    emailsToAcct[email] = i
        
        parentsToEmails = defaultdict(list)
        for e, a in emailsToAcct.items():
            par = uf.findParent(a)
            parentsToEmails[par].append(e)
        
        finalRes = []
        for par, emails in parentsToEmails.items():
            finalRes.append([accounts[par][0]] + sorted(emails))
        return finalRes

            
        







        