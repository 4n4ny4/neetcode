class Node:
    def __init__(self, val=None):
        self.children = {}
        self.val = val

class FileSystem:

    def __init__(self):
        self.fs = Node()

    def createPath(self, path: str, value: int) -> bool:
        path = [p for p in path.split('/') if p]
        curr = self.fs
        for p in path[:-1]:
            if p not in curr.children.keys():
                return False
            curr = curr.children[p]
        if path[-1] in curr.children:
            return False
        curr.children[path[-1]] = Node(value)
        return True

    def get(self, path: str) -> int:
        self.debug()
        path = [p for p in path.split('/') if p]
        curr = self.fs
        for p in path[:-1]:
            if p not in curr.children:
                return -1
            curr = curr.children[p]
        return curr.children[path[-1]].val if path[-1] in curr.children else -1

    def debug(self):
        q = deque()
        q.append(self.fs)
        while q:
            curr = q.popleft()
            print(curr.val)
            for _, child in curr.children.items():
                q.append(child)

        


# Your FileSystem object will be instantiated and called as such:
# obj = FileSystem()
# param_1 = obj.createPath(path,value)
# param_2 = obj.get(path)
