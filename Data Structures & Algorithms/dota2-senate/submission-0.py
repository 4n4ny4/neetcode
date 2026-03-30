class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate = list(senate)
        n = len(senate)
        D, R = deque(), deque()
        for i, sen in enumerate(senate):
            if sen == 'D':
                D.append(i)
            else:
                R.append(i)
        
        while D and R:
            d = D.popleft()
            r = R.popleft()

            if d < r:
                D.append(d + n)
            else:
                R.append(r + n)
        if not D:
            return "Radiant"
        else:
            return "Dire"
        
