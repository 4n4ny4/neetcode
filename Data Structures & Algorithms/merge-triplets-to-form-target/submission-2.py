class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        newTriplets = []
        for i in range(len(triplets)):
            if triplets[i][0] <= target[0] and triplets[i][1] <= target[1] and triplets[i][2] <= target[2]:
                newTriplets.append(triplets[i])
        
        first, second, third = False, False, False
        for i in range(len(newTriplets)):
            if newTriplets[i][0] == target[0]:
                first = True
            if newTriplets[i][1] == target[1]:
                second = True
            if newTriplets[i][2] == target[2]:
                third = True
        if first and second and third:
            return True
        else:
            return False
            