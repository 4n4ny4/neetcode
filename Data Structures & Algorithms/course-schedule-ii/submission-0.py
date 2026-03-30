class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        def dfs(node, adj, visited, path, topoSort):
            if node in path:
                return False
            if node in visited:
                return True
            visited.add(node)
            path.append(node)
            for neighbor in adj[node]:
                if not dfs(neighbor, adj, visited, path, topoSort):
                    return False
            path.pop()
            topoSort.append(node)
            return True
        adj = {}
        for i in range(numCourses):
            adj[i] = []
        for course, prereq in prerequisites:
            adj[course].append(prereq)
        visited = set()
        path = []
        topoSort = []
        for node in adj:
            if not dfs(node, adj, visited, path, topoSort):
                return []
        return topoSort