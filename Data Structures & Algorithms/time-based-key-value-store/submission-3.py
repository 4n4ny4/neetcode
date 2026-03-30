
class TimeMap:

    def __init__(self):
        self.sets = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.sets[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.sets.keys():
            return ""
        lst = self.sets[key]
        curr = len(lst) - 1
        for i in range(len(lst) - 1, -1, -1):
            if lst[i][0] > timestamp:
                curr -= 1
        if curr < 0:
            return ""
        else:
            return lst[curr][1]
        
        
