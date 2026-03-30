class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
        caclulate the time the cars will reach the destination and store in set()
        return the length of the set

        3 4 1 5
        """
        arr = [[position[i], speed[i]] for i in range(len(position))]
        arr.sort()
        dic = {}
        minTime = (target - arr[len(position) - 1][0])/arr[len(position) - 1][1]
        print(arr)
        for i in range(len(position)-1, -1, -1):
            r = (target - arr[i][0])/arr[i][1]
            print(minTime)
            if minTime > r:
                if minTime not in dic:
                    dic[minTime] = 0
                dic[minTime] += 1
                minTime = max(minTime, r)
                continue
            if r not in dic:
                dic[r] = 0
            dic[r] += 1
            minTime = max(minTime, r)
        print(dic)
        return len(dic)

            
            
