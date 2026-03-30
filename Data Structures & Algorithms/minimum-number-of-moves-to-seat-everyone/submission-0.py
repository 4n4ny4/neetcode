class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        """
        1 4 5 9 
        1 2 3 6
        0 + 2 + 2 + 3
        """
        seats.sort()
        students.sort()
        res = 0
        for i in range(len(seats)):
            res += abs(students[i] - seats[i])
        return res
