class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        def dfs(node, adj, visited, path):
            if node in path:
                return False
            if node in visited:
                return True
            path.append(node)
            visited.add(node)
            for neighbor in adj[node]:
                if not dfs(neighbor, adj, visited, path):
                    return False
            path.pop()
            return True
        

        adj = {}
        for i in range(0, numCourses):
            adj[i] = []
        for course, prereq in prerequisites:
            adj[course].append(prereq)
        
        visited = set()
        path = []
        for node in adj:
            if not dfs(node, adj, visited, path):
                return False
        return True