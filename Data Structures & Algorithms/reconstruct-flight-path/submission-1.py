class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        """
        idea is to do dfs but for all neighbors sort them beforehand
        """
        path = ["JFK"]
        adj = defaultdict(list)
        freq_map = defaultdict(int)
        for pt1, pt2 in tickets:
            adj[pt1].append(pt2)
            freq_map[(pt1, pt2)] += 1
        
        for key in adj:
            adj[key].sort()

        # dfs approach
        def dfs(parent, start, path):
            if len(path) == len(tickets) + 1:
                return True
            for nei in adj[start]:
                if freq_map[(start, nei)] == 0:
                    continue
                freq_map[(start, nei)] -= 1
                path.append(nei)
                if dfs(start, nei, path):
                    return True
                freq_map[(start, nei)] += 1
                path.pop()
               
            return False
        
        dfs(-1, "JFK", path)
        return path



            
            
       

